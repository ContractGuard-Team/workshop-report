"""Local preview of this Hugo report without Hugo: python report-preview.py [port], then open
http://localhost:8765/report-preview.html. Every page load re-reads content/, so F5 shows the last saved version.
Standard library only. Serves this folder on 127.0.0.1 only.
"""
import json
import re
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"


def parse(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    meta = {}
    for line in match.group(1).splitlines() if match else []:
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip('"')
    pre = re.sub(r"<[^>]+>", "", meta.get("pre", "")).strip()
    weight = meta.get("weight", "0")
    return {"title": meta.get("title", path.parent.name), "weight": int(weight) if weight.isdigit() else 0,
            "pre": pre, "md": text[match.end():] if match else text}


def pages():
    result = []
    for folder in sorted({p.parent for p in CONTENT.rglob("_index*.md")}):
        rel = folder.relative_to(CONTENT).as_posix()
        key = "/" if rel == "." else "/" + rel.lower() + "/"
        parent = None if key == "/" else ("/" + "/".join(rel.lower().split("/")[:-1]) + "/").replace("//", "/")
        entry = {"key": key, "parent": parent}
        for lang, name in (("vi", "_index.vi.md"), ("en", "_index.md")):
            if (folder / name).exists():
                entry[lang] = parse(folder / name)
        entry["weight"] = (entry.get("vi") or entry.get("en"))["weight"]
        result.append(entry)
    return result


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path.split("?")[0] != "/__pages.json":
            return super().do_GET()
        try:
            body = json.dumps(pages(), ensure_ascii=False).encode("utf-8")
            status = 200
        except Exception as error:  # a half-saved file: report it, keep serving
            body, status = json.dumps({"error": str(error)}).encode("utf-8"), 500
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(ROOT)))
    print(f"Report preview: http://localhost:{port}/report-preview.html  (Ctrl+C to stop)")
    server.serve_forever()
