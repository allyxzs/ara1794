"""ARA 1794 Sports Glossary Trilingual — trilingual sports glossary EN PT ES. Standard library only."""
import unicodedata

PORT = 17940
ACCENT = "#a78bfa"
# (en, pt, es, category)
ENTRIES = [('offside', 'impedimento', 'fuera de juego', 'football'), ('kickoff', 'saída de bola', 'saque inicial', 'football'), ('penalty kick', 'pênalti', 'penalti', 'football'), ('free kick', 'tiro livre', 'tiro libre', 'football'), ('corner kick', 'escanteio', 'tiro de esquina', 'football'), ('goalkeeper', 'goleiro', 'portero', 'football'), ('header', 'cabeceio', 'cabezazo', 'football'), ('dribble', 'drible', 'regate', 'football'), ('slam dunk', 'enterrada', 'mate', 'basketball'), ('free throw', 'lance livre', 'tiro libre', 'basketball'), ('rebound', 'rebote', 'rebote', 'basketball'), ('three-pointer', 'cesta de três', 'triple', 'basketball'), ('ace', 'ace', 'ace', 'tennis'), ('break point', 'break point', 'punto de quiebre', 'tennis'), ('tiebreak', 'tiebreak', 'muerte súbita', 'tennis'), ('marathon', 'maratona', 'maratón', 'running'), ('sprint', 'tiro de velocidade', 'esprint', 'running'), ('finish line', 'linha de chegada', 'línea de meta', 'running'), ('podium', 'pódio', 'podio', 'general'), ('warm-up', 'aquecimento', 'calentamiento', 'general'), ('referee', 'árbitro', 'árbitro', 'general'), ('whistle', 'apito', 'silbato', 'general'), ('championship', 'campeonato', 'campeonato', 'general'), ('medal', 'medalha', 'medalla', 'general')]
DEMO_TERMS = ["offside", "impedimento", "slam dunk", "tiebreak", "apito", "unknown term"]


def _norm(text):
    text = unicodedata.normalize("NFKD", str(text).strip().lower())
    return "".join(c for c in text if not unicodedata.combining(c))


_INDEX = {}
for _en, _pt, _es, _cat in ENTRIES:
    for _term in (_en, _pt, _es):
        _INDEX[_norm(_term)] = (_en, _pt, _es, _cat)


def lookup_one(term):
    hit = _INDEX.get(_norm(term))
    if hit is None:
        return {"term": term, "found": False, "en": None, "pt": None, "es": None, "category": None}
    en, pt, es, cat = hit
    return {"term": term, "found": True, "en": en, "pt": pt, "es": es, "category": cat}


def search(query):
    """Substring search across the three languages."""
    q = _norm(query)
    return [lookup_one(en) for en, pt, es, _ in ENTRIES
            if q in _norm(en) or q in _norm(pt) or q in _norm(es)]


def summarize(terms):
    if not terms:
        raise ValueError("terms must not be empty")
    rows = []
    for term in terms:
        if not str(term).strip():
            raise ValueError("term must not be empty")
        hit = lookup_one(term)
        rows.append({
            "name": str(term),
            "score": 100.0 if hit["found"] else 0.0,
            "verdict": (hit["en"] + " · " + hit["pt"] + " · " + hit["es"]) if hit["found"] else "not in glossary",
            "found": hit["found"], "en": hit["en"], "pt": hit["pt"], "es": hit["es"],
            "category": hit["category"],
        })
    rows.sort(key=lambda r: -r["score"])
    found = sum(1 for r in rows if r["found"])
    cats = {}
    for _, _, _, cat in ENTRIES:
        cats[cat] = cats.get(cat, 0) + 1
    return {"count": len(rows), "average": round(100.0 * found / len(rows), 2),
             "best": rows[0]["name"], "items": rows,
             "totals": {"found": found, "missing": len(rows) - found, "entries": len(ENTRIES)},
             "categories": cats}


def parse_terms(text):
    import json
    raw = json.loads(text)
    terms = raw.get("terms") if isinstance(raw, dict) else None
    if not isinstance(terms, list) or not terms:
        raise ValueError("expected terms list")
    return terms


def chart_svg():
    s = summarize(DEMO_TERMS)
    h = 90 + len(s["items"]) * 56
    out = ('<svg xmlns="http://www.w3.org/2000/svg" width="640" height="%d" '
           'viewBox="0 0 640 %d"><rect width="640" height="%d" fill="#0b1020"/>'
           '<text x="24" y="40" fill="#ffffff" font-size="22" font-weight="800">'
           'ARA 1794 — Sports Glossary Trilingual</text>\n') % (h, h, h)
    for i, r in enumerate(s["items"]):
        y = 70 + i * 56
        out += ('<text x="24" y="%d" fill="#e5e7eb" font-size="16">%s</text>'
                '<rect x="24" y="%d" width="520" height="16" rx="8" fill="#ffffff22"/>'
                '<rect x="24" y="%d" width="%d" height="16" rx="8" fill="%s"/>'
                '<text x="556" y="%d" fill="%s" font-size="17" font-weight="700">%.2f</text>\n'
                % (y + 18, r["name"], y + 26, y + 26, int(r["score"] * 5.2), ACCENT,
                   y + 40, ACCENT, r["score"]))
    return out + "</svg>\n"
