import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import ACCENT, DEMO_TERMS, PORT, chart_svg, parse_terms, summarize
from .web import PAGE

TITLES = {"en": "ARA 1794 — Sports Glossary Trilingual (demo, 2026-12-18)",
          "pt": "ARA 1794 — Glossário Esportivo Trilíngue (demo, 2026-12-18)",
          "es": "ARA 1794 — Glosario Deportivo Trilingüe (demo, 2026-12-18)"}


def show(terms, lang="en"):
    s = summarize(terms)
    print(TITLES.get(lang, TITLES["en"]))
    for r in s["items"]:
        print("- %-28s %6.2f  %s" % (r["name"], r["score"], r["verdict"]))
    print("%d terms · %.2f%% found · %d entries" % (s["count"], s["average"], s["totals"]["entries"]))


def serve():
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code, ctype, body):
            data = body.encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/":
                self._send(200, "text/html; charset=utf-8", PAGE)
            elif self.path == "/api/health":
                self._send(200, "application/json",
                           json.dumps({"ok": True, "agente": "ara1794", "porta": PORT}))
            elif self.path == "/api/demo":
                self._send(200, "application/json", json.dumps(summarize(DEMO_TERMS), ensure_ascii=False))
            else:
                self._send(404, "application/json", json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/lookup":
                self._send(404, "application/json", json.dumps({"error": "not found"}))
                return
            body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
            try:
                self._send(200, "application/json",
                           json.dumps(summarize(parse_terms(body)), ensure_ascii=False))
            except Exception as exc:
                self._send(400, "application/json", json.dumps({"error": str(exc)}))

        def log_message(self, *args):
            pass

    print("ARA 1794 Sports Glossary Trilingual at http://127.0.0.1:%d" % PORT)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args else "en"
    try:
        if not args:
            print("usage: demo [--lang en|pt|es] | lookup <file.json> | grafico [path] | serve | --version")
        elif args[0] in ("--version", "version"):
            print("ara1794 1.0.0")
        elif args[0] == "demo":
            show(DEMO_TERMS, lang)
        elif args[0] == "lookup":
            with open(args[1], encoding="utf-8") as fh:
                show(parse_terms(fh.read()), lang)
        elif args[0] == "grafico":
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(chart_svg())
            else:
                sys.stdout.write(chart_svg())
        elif args[0] == "serve":
            serve()
        else:
            print("usage: demo [--lang en|pt|es] | lookup <file.json> | grafico [path] | serve | --version")
            return 2
    except Exception as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    return 0
