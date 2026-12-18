# ARA 1794 — Sports Glossary Trilingual

English · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**The same game, in three languages.**

## What it does

Looks up sports terms across English, Portuguese and Spanish (24 built-in entries: football, basketball, tennis, running and general), accent- and case-insensitive, and reports which of your terms are missing.

Input JSON: `{"terms":["offside","apito"]}` — see `exemplo/exemplo.json`.
Interface: glossary whistle cards, dark premium dashboard, accent `#a78bfa`. Trilingual EN/PT/ES
(selector + saved preference, English by default).

## Demo result (fixed offline data, 2026-12-18)

| Item | Score | Verdict |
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

## Run it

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

## Tests

`make check` — unit/integration tests (including EN/PT/ES dictionary parity and the
three READMEs), deterministic `grafico.svg` diff, demo and the example command.

## Privacy

Local-first: binds only `127.0.0.1:17940`, standard library only, zero
dependencies, no CDN, no telemetry, no external network.

## Honest limits

A starter glossary, not an official dictionary: regional usage varies (for example Brazilian vs European Portuguese). For official rules, check the federation's own terminology.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
