[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2082 · Cuaderno de la Nave Generacional

<img src="assets/logo.svg" width="96" alt="logo">

**Un mundo que debe sobrevivir a sus constructores.**

## Qué hace

Cuaderno para naves generacionales: generaciones a bordo, área de bioma para comida y oxígeno, ciclo diario de agua, nota de cierre ecológico, margen poblacional y riesgo de diversidad genética.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinista, sin conexión, datos ficticios)

```text
Generation Ship Notebook — demo (fictional ships, fixed reference 2026-12-18)
Cathedral Hull (fictional)         score  99.2  resilient  8 generations  closure 99.0  margin 25.6%  genetic risk 0.0
Long Meadow (fictional)            score  92.7  resilient  13 generations  closure 90.2  margin 2.7%  genetic risk 0.0
Ark of Small Hours (fictional)     score  60.0  fragile    36 generations  closure 73.1  margin -15.2%  genetic risk 0.79
Thin Seed (fictional)              score  43.4  critical   56 generations  closure 56.3  margin -36.1%  genetic risk 0.955
Thought experiment: no such ship exists; centuries of ecological closure are unproven.
```

## Cómo ejecutarlo

Cero dependencias, solo biblioteca estándar. La interfaz web abre en inglés y ofrece EN/PT/ES con la elección guardada en localStorage.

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

## Pruebas

Las pruebas cubren la matemática del núcleo, validaciones, los diccionarios trilingües de la interfaz (mismas claves en EN/PT/ES), el selector de idioma, los tres README enlazados y la API HTTP.

```sh
make test
```

## Privacidad

Local-first: el servidor escucha solo en 127.0.0.1, no hace peticiones externas, sin CDN, telemetría ni cuentas. Tus datos nunca salen de esta máquina.

## Límites honestos

Cuaderno de experimento mental: cierre ecológico, genética y sociedad durante siglos son profundamente inciertos y no existe tal nave. Números ilustrativos, no ingeniería.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
