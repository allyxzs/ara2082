[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2082 · Caderno da Nave Geracional

<img src="assets/logo.svg" width="96" alt="logo">

**Um mundo que precisa viver mais que seus construtores.**

## O que faz

Caderno para naves geracionais: gerações a bordo, área de bioma para comida e oxigênio, ciclo diário de água, nota de fechamento ecológico, margem populacional e risco de diversidade genética.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinística, offline, dados fictícios)

```text
Generation Ship Notebook — demo (fictional ships, fixed reference 2026-12-18)
Cathedral Hull (fictional)         score  99.2  resilient  8 generations  closure 99.0  margin 25.6%  genetic risk 0.0
Long Meadow (fictional)            score  92.7  resilient  13 generations  closure 90.2  margin 2.7%  genetic risk 0.0
Ark of Small Hours (fictional)     score  60.0  fragile    36 generations  closure 73.1  margin -15.2%  genetic risk 0.79
Thin Seed (fictional)              score  43.4  critical   56 generations  closure 56.3  margin -36.1%  genetic risk 0.955
Thought experiment: no such ship exists; centuries of ecological closure are unproven.
```

## Como rodar

Zero dependências, só biblioteca padrão. A interface web abre em inglês e oferece EN/PT/ES com a escolha salva em localStorage.

```sh
./bin/ara2082 demo
./bin/ara2082 notebook exemplo/ships.json
./bin/ara2082 grafico assets/grafico.svg   # TypeScript build prints the SVG to stdout instead
./bin/ara2082 serve                       # http://127.0.0.1:20820
./bin/ara2082 --version
make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara2082","porta":20820}`
- `GET /api/demo` → deterministic demo results
- `POST /api/notebook` → one scenario object (or a list under the example file key) as JSON

## Testes

Os testes cobrem a matemática do núcleo, validações, os dicionários trilíngues da interface (mesmas chaves em EN/PT/ES), o seletor de idioma, os três READMEs linkados e a API HTTP.

```sh
make test
```

## Privacidade

Local-first: o servidor escuta só em 127.0.0.1, não faz requisições externas, sem CDN, telemetria ou contas. Seus dados nunca saem desta máquina.

## Limites honestos

Caderno de experimento mental: fechamento ecológico, genética e sociedade ao longo de séculos são profundamente incertos e nenhuma nave assim existe. Números ilustrativos, não engenharia.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
