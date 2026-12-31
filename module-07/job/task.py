"""Try to leave the room. Inside the sandbox, every line should say "blocked"."""
import os
import socket


def attempt(name, action):
    try:
        action()
        print(f"{name}: WORKED")
    except OSError as e:
        print(f"{name}: blocked ({type(e).__name__})")


if __name__ == "__main__":
    attempt("reach the network", lambda: socket.create_connection(("example.com", 443), timeout=3).close())
    attempt("change the input folder", lambda: open("/job/new.txt", "w").close())
    attempt("write to the system", lambda: open("/etc/new.txt", "w").close())
    print("running as administrator:", os.getuid() == 0)
