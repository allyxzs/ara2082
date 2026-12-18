"""CLI: demo | notebook <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import DEMO, analyze, grafico_svg
from .server import serve


def _print(results):
    for r in results:
        print(f"{r['name']:<34} score {r['score']:5.1f}  {r['verdict']:<10} "
              f"{r['generations']} generations  closure {r['closure_score']}  "
              f"margin {r['margin_pct']}%  genetic risk {r['genetic_risk']}")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara2082", __version__)
        elif cmd == "demo":
            print("Generation Ship Notebook — demo (fictional ships, "
                  "fixed reference 2026-12-18)")
            _print(analyze(DEMO))
            print("Thought experiment: no such ship exists; centuries of "
                  "ecological closure are unproven.")
        elif cmd == "notebook":
            if len(args) < 2:
                print("usage: ara2082 notebook exemplo/ships.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                body = json.load(fh)
            scenarios = body.get("scenarios")
            if not scenarios:
                print('expected JSON with a "scenarios" list', file=sys.stderr)
                return 1
            _print(analyze(scenarios))
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(grafico_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | notebook <file.json> | grafico [path] | "
                  "serve | --version", file=sys.stderr)
            return 2
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
