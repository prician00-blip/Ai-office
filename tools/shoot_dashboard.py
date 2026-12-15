#!/usr/bin/env python3
"""로컬/라이브 Ai-office 대시보드 스크린샷 + 렌더 검증."""
import sys
import pathlib
from playwright.sync_api import sync_playwright

target = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
prefix = sys.argv[2] if len(sys.argv) > 2 else "local"
outdir = pathlib.Path("downloads/ai-office-preview")
outdir.mkdir(parents=True, exist_ok=True)

errors = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, viewport in [("desktop", {"width": 1440, "height": 1400}), ("mobile", {"width": 390, "height": 1600})]:
        ctx = browser.new_context(viewport=viewport, device_scale_factor=1)
        page = ctx.new_page()
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(target, wait_until="load")
        try:
            page.wait_for_function(
                "() => { const el = document.querySelector('#summary-grid .summary-card__value'); return el && el.textContent.trim() !== '' && el.textContent.trim() !== '—'; }",
                timeout=15000,
            )
        except Exception as exc:  # noqa: BLE001
            errors.append("wait: " + str(exc))
        page.wait_for_timeout(2500)
        summary = page.eval_on_selector_all(
            "#summary-grid .summary-card",
            "els => els.map(e => e.innerText.replace(/\\n/g, ' | '))",
        )
        booths = page.eval_on_selector_all(
            "#booths .booth",
            "els => els.map(e => e.innerText.replace(/\\n/g, ' | '))",
        )
        footer = page.eval_on_selector("#footer-version", "e => e.textContent")
        issues_card = page.eval_on_selector_all(
            "#summary-grid .summary-card", "els => els.map(e => e.innerText)"
        )
        path = outdir / f"{prefix}-{name}.png"
        page.screenshot(path=str(path), full_page=True)
        print(f"--- {name} {viewport['width']}x{viewport['height']} -> {path}")
        print("summary:", summary)
        print("booths:", booths)
        print("footer:", footer)
        print("cards:", [c.replace("\n", " / ") for c in issues_card])
        ctx.close()
    browser.close()

print("console/page errors:", errors if errors else "none")
