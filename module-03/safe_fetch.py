"""Video 3.4: fetch a web address without being sent into your own network (SSRF).

Run it to see the checks. The examples use pretend DNS and pretend pages, so nothing is requested.
"""
import http.client
import ipaddress
import socket
import ssl
from urllib.parse import urljoin, urlsplit

ALLOWED_HOSTS = {"example.com", "www.example.com"}
MAX_HOPS = 3
MAX_BYTES = 1_000_000


class Blocked(Exception):
    pass


def resolve(host):
    return socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)[0][4][0]


def is_internal(ip):
    ip = ipaddress.ip_address(ip)
    ip = getattr(ip, "ipv4_mapped", None) or ip       # ::ffff:10.0.0.1 is 10.0.0.1
    return not ip.is_global or ip.is_multicast        # private, loopback, link local (cloud metadata) and more


def get(url, ip):
    """One request to exactly this IP. Asking DNS again here could give a different, internal address."""
    parts = urlsplit(url)
    conn = http.client.HTTPSConnection(parts.hostname, 443, timeout=5)
    raw = socket.create_connection((ip, 443), timeout=5)
    try:
        conn.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=parts.hostname)
        conn.request("GET", (parts.path or "/") + (f"?{parts.query}" if parts.query else ""))
        r = conn.getresponse()
        return r.status, r.getheader("Location"), r.read(MAX_BYTES)
    finally:
        conn.close()
        raw.close()


def safe_fetch(url, resolve=resolve, get=get):
    for _ in range(MAX_HOPS):
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.port not in (None, 443):
            raise Blocked("only https on the normal port")
        if parts.hostname not in ALLOWED_HOSTS:       # before DNS, so a lookup can't leak anything
            raise Blocked(f"not on the list: {parts.hostname}")
        ip = resolve(parts.hostname)
        if is_internal(ip):
            raise Blocked(f"internal address: {ip}")

        status, location, body = get(url, ip)
        if status not in (301, 302, 303, 307, 308) or not location:
            return body
        url = urljoin(url, location)                  # check the next hop, too
    raise Blocked("too many redirects")


if __name__ == "__main__":
    public, metadata = (lambda host: "93.184.215.14"), (lambda host: "169.254.169.254")
    page = lambda url, ip: (200, None, b"hello")
    bounce = lambda url, ip: (302, "https://169.254.169.254/latest/meta-data/", b"")
    loop = lambda url, ip: (302, "/again", b"")

    print("allowed page:", safe_fetch("https://example.com/", public, page))
    attacks = {
        "cloud metadata address": ("https://169.254.169.254/", metadata, page),
        "unknown host": ("https://evil.example/", public, page),
        "good name, internal IP": ("https://example.com/", metadata, page),
        "hidden IPv4 in IPv6": ("https://example.com/", lambda host: "::ffff:10.0.0.1", page),
        "redirect to the inside": ("https://example.com/", public, bounce),
        "endless redirects": ("https://example.com/", public, loop),
        "local file": ("file:///etc/passwd", public, page),
    }
    for name, args in attacks.items():
        try:
            safe_fetch(*args)
        except Blocked as e:
            print(f"{name}: BLOCKED, {e}")
        else:
            raise SystemExit(f"{name} got through")
