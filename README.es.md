# ARA 1794 — Glosario Deportivo Trilingüe

[English](README.md) · [Português](README.pt-BR.md) · Español

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**El mismo juego, en tres idiomas.**

## Qué hace

Consulta términos deportivos en inglés, portugués y español (24 entradas: fútbol, baloncesto, tenis, carrera y general), sin distinguir acentos ni mayúsculas, e indica los términos que faltan.

Input JSON: `{"terms":["offside","apito"]}` — see `exemplo/exemplo.json`.
Interface: glossary whistle cards, dark premium dashboard, accent `#a78bfa`. Trilingual EN/PT/ES
(selector + saved preference, English by default).

## Resultado de la demo (datos fijos sin conexión, 2026-12-18)

| Elemento | Nota | Veredicto |
|---|---:|---|
| offside | 100.00 | In the glossary |
| impedimento | 100.00 | In the glossary |
| slam dunk | 100.00 | In the glossary |
| tiebreak | 100.00 | In the glossary |
| apito | 100.00 | In the glossary |
| unknown term | 0.00 | Not in glossary |

Average **83.33** · best **offside** · totals `{"found": 5.0}`

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make check
./bin/ara1794 demo
./bin/ara1794 lookup exemplo/exemplo.json
./bin/ara1794 grafico assets/grafico.svg
./bin/ara1794 serve   # http://127.0.0.1:17940
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1794","porta":17940}`
- `GET /api/demo`
- `POST /api/lookup` with the JSON above

## Pruebas

`make check` — unit/integration tests (including EN/PT/ES dictionary parity and the
three READMEs), deterministic `grafico.svg` diff, demo and the example command.

## Privacidad

Local-first: binds only `127.0.0.1:17940`, standard library only, zero
dependencies, no CDN, no telemetry, no external network.

## Límites honestos

A starter glossary, not an official dictionary: regional usage varies (for example Brazilian vs European Portuguese). For official rules, check the federation's own terminology.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
