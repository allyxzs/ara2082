[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2082 · Generation Ship Notebook

<img src="assets/logo.svg" width="96" alt="logo">

**A world that must outlive its builders.**

## What it does

Notebook for multi-generation starships: generations aboard, biome area for food and oxygen, daily water loop, ecological closure score, population margin and genetic-diversity risk.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (deterministic, offline, fictional data)

```text
Generation Ship Notebook — demo (fictional ships, fixed reference 2026-12-18)
Cathedral Hull (fictional)         score  99.2  resilient  8 generations  closure 99.0  margin 25.6%  genetic risk 0.0
Long Meadow (fictional)            score  92.7  resilient  13 generations  closure 90.2  margin 2.7%  genetic risk 0.0
Ark of Small Hours (fictional)     score  60.0  fragile    36 generations  closure 73.1  margin -15.2%  genetic risk 0.79
Thin Seed (fictional)              score  43.4  critical   56 generations  closure 56.3  margin -36.1%  genetic risk 0.955
Thought experiment: no such ship exists; centuries of ecological closure are unproven.
```

## Run it

Zero dependencies, standard library only. The web UI opens in English and offers EN/PT/ES with the choice saved in localStorage.

```sh
./bin/ara2082 demo
./bin/ara2082 notebook exemplo/ships.json
./bin/ara2082 grafico assets/grafico.svg   # TypeScript build prints the SVG to stdout instead
./bin/ara2082 serve                       # http://127.0.0.1:20820
./bin/ara2082 --version
make check
```

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara2082","porta":20820}`
- `GET /api/demo` → deterministic demo results
- `POST /api/notebook` → one scenario object (or a list under the example file key) as JSON

## Tests

Tests cover the core math, validation, the trilingual UI dictionaries (same keys in EN/PT/ES), the language selector, the three linked READMEs and the HTTP API.

```sh
make test
```

## Privacy

Local-first: the server binds only to 127.0.0.1, makes no external requests, has no CDN, telemetry or accounts. Your inputs never leave this machine.

## Honest limits

A thought-experiment notebook: closure, genetics and society over centuries are deeply uncertain and no such ship exists. Numbers are illustrative, not engineering.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
