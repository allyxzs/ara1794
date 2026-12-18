# ARA 1794 — Glossário Esportivo Trilíngue

[English](README.md) · Português · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**O mesmo jogo, em três idiomas.**

## O que faz

Consulta termos esportivos em inglês, português e espanhol (24 verbetes: futebol, basquete, tênis, corrida e geral), sem diferenciar acentos ou caixa, e aponta os termos que faltam.

Input JSON: `{"terms":["offside","apito"]}` — see `exemplo/exemplo.json`.
Interface: glossary whistle cards, dark premium dashboard, accent `#a78bfa`. Trilingual EN/PT/ES
(selector + saved preference, English by default).

## Resultado da demo (dados fixos offline, 2026-12-18)

| Item | Nota | Veredito |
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

## Como rodar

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

## Testes

`make check` — unit/integration tests (including EN/PT/ES dictionary parity and the
three READMEs), deterministic `grafico.svg` diff, demo and the example command.

## Privacidade

Local-first: binds only `127.0.0.1:17940`, standard library only, zero
dependencies, no CDN, no telemetry, no external network.

## Limites honestos

A starter glossary, not an official dictionary: regional usage varies (for example Brazilian vs European Portuguese). For official rules, check the federation's own terminology.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
