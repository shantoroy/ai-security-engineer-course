// Video 3.4: show a model's answer without letting it write the page.
// Uses react-markdown (npm install react-markdown).
import Markdown from "react-markdown";

const SAFE = ["p", "strong", "em", "ul", "ol", "li", "code", "pre", "blockquote", "a", "img"];
const IMAGE_HOSTS = ["images.example.com"]; // your own list; keep it short

// An image loads by itself, so its address can carry private text out.
function SafeImage({ src, alt }) {
  try {
    const url = new URL(src);
    if (url.protocol === "https:" && IMAGE_HOSTS.includes(url.hostname)) return <img src={url.origin + url.pathname} alt={alt} />;
  } catch {
    // not a full address: fall through
  }
  return <span>[image not shown]</span>;
}

// Never this:  <div dangerouslySetInnerHTML={{ __html: answer }} />
export default function ChatMessage({ answer }) {
  // skipHtml drops raw HTML. Without it, react-markdown shows the tags as plain text. Neither runs it.
  return (
    <Markdown skipHtml allowedElements={SAFE} components={{ img: SafeImage }}>
      {answer}
    </Markdown>
  );
}

// Second lock, a header sent by your server:
// Content-Security-Policy: default-src 'self'; script-src 'self'; img-src 'self' https://images.example.com
