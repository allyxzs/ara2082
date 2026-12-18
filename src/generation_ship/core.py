"""Generation Ship Notebook core.

Ecology and society arithmetic for a multi-generation starship: how many
generations live aboard, how much biome area food and oxygen need, the
daily water loop, ecological closure and genetic-diversity risk.
A thought-experiment notebook — no such ship exists, numbers illustrative.
"""
from __future__ import annotations

import math

GENERATION_YEARS = 25
FOOD_AREA_M2_PER_PERSON = 55.0    # intensive hydroponics, kcal basis
OXYGEN_AREA_M2_PER_PERSON = 18.0  # photosynthetic area share
WATER_KG_PER_PERSON_DAY = 12.0    # full loop incl. hygiene and agriculture
# Effective population below ~500 risks losing genetic diversity over
# centuries; above ~2000 is comparatively comfortable (rule of thumb).
GENETIC_COMFORT_POP = 2000


def _check(cond, msg):
    if not cond:
        raise ValueError(msg)


def validate(s):
    pop = s.get("population")
    _check(isinstance(pop, (int, float)) and 1 <= pop <= 10_000_000,
           "population must be in [1,10000000]")
    years = s.get("voyage_years")
    _check(isinstance(years, (int, float)) and 0 < years <= 100_000,
           "voyage_years must be in (0,100000]")
    area = s.get("biome_area_m2")
    _check(isinstance(area, (int, float)) and area > 0,
           "biome_area_m2 must be > 0")
    rec = s.get("recycling")
    _check(isinstance(rec, (int, float)) and 0 <= rec <= 1,
           "recycling must be in [0,1]")
    decks = s.get("decks", 1)
    _check(isinstance(decks, (int, float)) and 1 <= decks <= 1000,
           "decks must be in [1,1000]")


def generations_aboard(voyage_years):
    """Whole generations that live and die aboard (25-year generations)."""
    return math.ceil(voyage_years / GENERATION_YEARS)


def genetic_risk(population):
    """0 (comfortable) .. 1 (severe bottleneck) rule-of-thumb risk."""
    if population >= GENETIC_COMFORT_POP:
        return 0.0
    return round(1 - population / GENETIC_COMFORT_POP, 3)


def notebook(s):
    """Compute one ship scenario page."""
    validate(s)
    pop = float(s["population"])
    years = float(s["voyage_years"])
    area = float(s["biome_area_m2"])
    recycling = float(s["recycling"])
    decks = int(s.get("decks", 1))
    food_area = pop * FOOD_AREA_M2_PER_PERSON
    oxygen_area = pop * OXYGEN_AREA_M2_PER_PERSON
    needed = food_area + oxygen_area
    margin_pct = (area - needed) / needed * 100
    # Closure: recycling quality dominates; biome margin and deck
    # redundancy (one deck can fail) help; very long voyages erode it.
    margin_term = max(-30.0, min(20.0, margin_pct * 0.25))
    deck_term = min(8.0, (decks - 1) * 1.2)
    erosion = min(18.0, years / 100.0)
    closure = max(0.0, min(100.0, recycling * 82 + margin_term + deck_term - erosion + 6))
    risk = genetic_risk(pop)
    score = round(max(0.0, min(100.0, closure * 0.75 + (1 - risk) * 25)), 1)
    if score >= 70 and margin_pct >= 0:
        verdict = "resilient"
    elif score >= 45:
        verdict = "fragile"
    else:
        verdict = "critical"
    return {
        "name": s.get("name") or "Custom",
        "generations": generations_aboard(years),
        "food_area_needed_m2": round(food_area),
        "oxygen_area_m2": round(oxygen_area),
        "water_loop_kg_day": round(pop * WATER_KG_PER_PERSON_DAY),
        "closure_score": round(closure, 1),
        "margin_pct": round(margin_pct, 1),
        "genetic_risk": risk,
        "score": score,
        "verdict": verdict,
    }


def analyze(scenarios):
    _check(isinstance(scenarios, list) and len(scenarios) > 0,
           "no scenarios given")
    return sorted((notebook(s) for s in scenarios),
                  key=lambda r: r["score"], reverse=True)


DEMO = [
    {"name": "Long Meadow (fictional)", "population": 2400, "voyage_years": 320,
     "biome_area_m2": 180000, "recycling": 0.96, "decks": 9},
    {"name": "Ark of Small Hours (fictional)", "population": 420, "voyage_years": 900,
     "biome_area_m2": 26000, "recycling": 0.93, "decks": 4},
    {"name": "Cathedral Hull (fictional)", "population": 12000, "voyage_years": 180,
     "biome_area_m2": 1100000, "recycling": 0.98, "decks": 16},
    {"name": "Thin Seed (fictional)", "population": 90, "voyage_years": 1400,
     "biome_area_m2": 4200, "recycling": 0.88, "decks": 2},
]


def grafico_svg():
    """Deterministic SVG bar chart of demo resilience scores."""
    results = analyze(DEMO)
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 420">',
        '<rect width="720" height="420" fill="#070b12"/>',
        '<text x="36" y="48" fill="#e8eef7" font-family="sans-serif" '
        'font-size="24" font-weight="bold">Generation Ship Notebook — demo resilience</text>',
    ]
    for i, r in enumerate(results):
        y = 90 + i * 76
        w = r["score"] * 5.6
        lines.append(
            f'<text x="36" y="{y}" fill="#9fb2c8" font-family="sans-serif" '
            f'font-size="15">{r["name"]} · {r["generations"]} generations</text>')
        lines.append(f'<rect x="36" y="{y + 10}" width="{w:.1f}" height="26" rx="8" fill="#38bdf8"/>')
        lines.append(
            f'<text x="{48 + w:.1f}" y="{y + 29}" fill="#e0f2fe" '
            f'font-family="sans-serif" font-size="16" font-weight="bold">{r["score"]:.1f}</text>')
    lines.append(
        '<text x="36" y="402" fill="#8fa4bd" font-family="sans-serif" '
        'font-size="13">Fictional ships · thought experiment · ARA 2082</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
