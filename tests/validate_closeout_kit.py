#!/usr/bin/env python3
"""Validate ohqs-contractor-closeout-kit bundled OHQS v1.13.0 data, DOM safety, and link hygiene."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

EXCLUDED_STATES = {"UT", "NJ", "CT", "RI", "ID"}
EXCLUDED_PACKS = {
    "adu.installation",
    "concrete_leveling.repair",
    "epoxy_garage_floor.installation",
    "french_drain.installation",
    "gutter_guard.installation",
    "metal_roofing.installation",
    "spray_foam_insulation.installation",
    "water_softener.installation",
}
REQUIRED_LINKS = [
    "https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder",
    "https://instabids.ai/us/building-permits",
    "https://instabids.ai/us/scope-checklists/coverage",
    "https://instabids.ai",
]


def main() -> None:
    data_js = (SITE / "closeout-data.js").read_text(encoding="utf-8")
    marker = "window.OHQS_CLOSEOUT_DATA = "
    idx = data_js.index(marker)
    bundle = json.loads(data_js[idx + len(marker):].strip().rstrip(";"))

    trades = bundle["trades"]
    overlays = bundle["overlays"]
    assert len(trades) == 75, f"Expected 75 trades, got {len(trades)}"
    assert sum(1 for t in trades if t["has_five_module"]) == 73
    assert len(overlays) == 77, f"Expected 77 overlays, got {len(overlays)}"

    trade_ids = {t["pack_id"] for t in trades}
    assert not (trade_ids & EXCLUDED_PACKS), f"Excluded Wave 14 pack leaked: {trade_ids & EXCLUDED_PACKS}"

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 46 and "DC" in states, f"Expected 46 jurisdictions, got {len(states)}"
    assert len(cities) == 63, f"Expected 63 cities, got {len(cities)}"
    assert not (states & EXCLUDED_STATES), f"Held state leaked: {states & EXCLUDED_STATES}"

    ov_ids = {o["overlay_id"] for o in overlays}
    assert "az-phoenix__work-exempt-from-permit-building-and-electrical" in ov_ids, "Expected Phoenix AZ overlay live"
    assert "fl-tampa__work-exempt-and-express-permits" in ov_ids, "Expected Tampa FL overlay live"
    for req_pid in ("pool_service.maintenance", "swimming_pool.repair", "pool_leak_detection.repair", "pool_equipment.replacement"):
        assert req_pid in trade_ids, f"Missing Wave 20 pack {req_pid}"
    for tr in trades:
        assert tr.get("complexity_tier") in {"light", "standard", "heavy"}, f"Bad complexity_tier on {tr['pack_id']}"
        assert tr.get("permit_relevance") in {"none", "conditional", "typical"}, f"Bad permit_relevance on {tr['pack_id']}"
    for o in overlays:
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        assert len(o["source_urls"]) >= 1

    html = (SITE / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for forbidden in ("innerHTML", "outerHTML", "localStorage", "sessionStorage", "document.cookie", "indexedDB", "fetch("):
        assert forbidden not in html, f"Forbidden token {forbidden!r} in site/index.html"

    for label, text in (("site/index.html", html), ("README.md", readme), ("site/closeout-data.js", data_js)):
        assert not re.search(r"\$\d", text), f"Unexpected dollar figure in {label}"
        assert "instabids.ai/r/" not in text, f"Unprefixed /r/ URL in {label}"
        assert "cornell" not in text.lower(), f"Cornell mention in {label}"

    for label, text in (("site/index.html", html), ("README.md", readme)):
        for banned in (
            r"\bpilot\b",
            r"\bnon-pilot\b",
            r"\bbacked by\b",
            r"\bvetted\b",
            r"\bverified\b",
            r"\blicensed\b",
            r"\bcheapest\b",
            r"\blowest\b",
            r"\bguaranteed\b",
        ):
            assert not re.search(banned, text, flags=re.I), f"Banned wording {banned} in {label}"

    assert "Send to Any Contractor" in html, "Missing Send to Any Contractor export in index.html"
    assert "complexity_tier" in html and "permit_relevance" in html, "Missing v1.1 adaptive fields in index.html"
    for url in REQUIRED_LINKS:
        assert url in html, f"Missing required canonical link {url}"

    for tag in re.findall(r"<a\b[^>]*>", html, flags=re.I | re.S):
        if "instabids.ai" in tag:
            assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel on instabids.ai link: {tag}"

    print(
        f"CLOSEOUT_KIT_OK trades={len(trades)} five_module=73 overlays={len(overlays)} "
        f"jurisdictions={len(states)} cities={len(cities)} zero_fetch=true zero_innerHTML=true"
    )


if __name__ == "__main__":
    main()
