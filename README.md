# OHQS Home Remodel Punch-List, Final Inspection & Project Closeout Kit

[![Validate Closeout Kit](https://github.com/instabids/ohqs-contractor-closeout-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/instabids/ohqs-contractor-closeout-kit/actions/workflows/ci.yml)

> InstaBids is an AI-run marketplace for homeowners and property managers: describe a home job once, by chat or through your own AI assistant, add photos, and contractors bid in writing on the same scope, compared apples to apples, with no phone calls or home visits before you pick.

Homeowners anywhere in the US can post a job; once you send it, InstaBids finds contractors to bid on it.

**Live Interactive Studio (GitHub Pages):** [instabids.github.io/ohqs-contractor-closeout-kit](https://instabids.github.io/ohqs-contractor-closeout-kit/)

---

## What It Does

A pure client-side, zero-dependency, zero-cookie **Home Remodel Punch-List, Final Inspection & Project Closeout Packet Builder** powered by bundled **Open Home Quote Standard (`OHQS v1.10.0`)** data (`59` published trade packs, `57` live 5-module packs, and `71` published municipal permit overlays across `45` U.S. states + Washington, D.C. / `57` cities):

1. **Trade-by-Trade Final Walkthrough Punch-List (`59` OHQS `v1.10.0` Packs):** Seeds walkthrough verification items from each trade's structured OHQS scope items and exclusions, plus lets homeowners and property managers log custom room-by-room punch items by severity (`Deficiency`, `Touch-up`, `Documentation`) and status (`Open`, `Resolved`).
2. **Final Municipal Inspection Sign-Off Tracker (`71` Overlays · `45` States + DC · `57` Cities):** Displays the matched municipal building department, ordinance or permit packet, submittal & inspection checklist items, verbatim official public-record excerpts, SHA-256 capture hashes, official source URLs, and verbatim public disclaimers.
3. **O&M Manuals & Manufacturer Warranty Packet Checklist:** Tracks equipment model/serial documentation, manufacturer warranty registration cards, care & maintenance manuals, permit final sign-off card, and closeout paperwork as a neutral informational checklist (not legal advice).
4. **Offline Exports:** 1-click **Print / Save PDF** (`@media print` layout), **Download Markdown (`.md`)**, and **Download JSON (`.json`)**.

---

## Privacy, Security & Product Boundaries

- **100% Client-Side & Zero Network Requests:** All OHQS `v1.10.0` data ships in `site/closeout-data.js` — zero runtime `fetch()`, zero cookies, zero `localStorage`/`sessionStorage`, zero telemetry, and zero `innerHTML`.
- **Zero Invented Prices & No Legal Advice:** Tracks physical scope completion, municipal public-record references, and documentation handoff only — never dollar prices, retainage calculations, or legal advice.

---

## Canonical Resources on `instabids.ai`

- **Contractor Bid-Sheet Builder:** [instabids.ai/us/scope-checklists/contractor-bid-sheet-builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder)
- **U.S. Building Permits Reference Hub:** [instabids.ai/us/building-permits](https://instabids.ai/us/building-permits)
- **OHQS Coverage Matrix:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **InstaBids Open Source Hub:** [instabids.github.io](https://instabids.github.io/)

## Local Validation

```bash
python3 tests/validate_closeout_kit.py
```

## License

Code: [MIT License](LICENSE) · Bundled OHQS `v1.10.0` Data: [CC BY 4.0](DATA-LICENSE.md) — © 2026 InstaBids Labs, Inc. ([instabids.ai](https://instabids.ai)).
