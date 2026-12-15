"""Offline UI pilot. Run with Python 3.11+, Playwright and cached Chromium."""
import asyncio
import json
import random
from time import monotonic
from playwright.async_api import TimeoutError as BrowserTimeout
from playwright.async_api import async_playwright

HTML = """
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'">
<button>A</button><button>B</button><button>help</button><button>reset</button>
<button>finishA</button><button>finishB</button>
<p id="current"></p><p id="result"></p>
<script>
let pending = new Set(), selected = '', done = new Set()
function render(action) {
  if (action === 'reset') {
    pending.clear()
    done.clear()
    selected = result.textContent = ''
  } else if (action === 'A' || action === 'B') {
    selected = action
    pending.add(action)
    result.textContent = ''
  } else if (action.startsWith('finish')) {
    const key = action.slice(-1)
    pending.delete(key)
    if (key === selected || (done.has(selected) && window.fault === key))
      result.textContent = key === 'A' ? 'apple' : 'banana'
    done.add(key)
  }
  current.textContent = selected
  for (const button of document.querySelectorAll('button')) {
    const key = button.textContent
    button.disabled = key.startsWith('finish') ? !pending.has(key.slice(-1))
      : pending.has(key) || done.has(key)
  }
}
for (const button of document.querySelectorAll('button'))
  button.onclick = () => render(button.textContent)
render('reset')
</script>
"""


def mismatch(order, label, value):
    # Derive intent and completion solely from dispatched inputs.
    intent = next((key for key in reversed(order) if key in ("A", "B")), "")
    completed = "finish" + intent in order
    expected = {"A": "apple", "B": "banana"}[intent] if completed else ""
    return (label, value) != (intent, expected)


async def trial(browser, mode, seed, fault, seconds=60):
    rng = random.Random(seed)
    async with await browser.new_context(offline=True, service_workers="block") as context:
        await context.route("**/*", lambda route: route.abort())
        page = await context.new_page()
        await page.set_content(HTML)
        await page.evaluate("value => window.fault = value", fault)
        history = []
        order = []
        start = monotonic()
        hits = failures = 0
        pending = None
        try:
            async with asyncio.timeout(seconds):
                for i in range(50):
                    choices = await page.locator("button:enabled").all_text_contents()
                    if mode == "fixed":
                        action = ["A", "B", "finishB", "finishA", "reset"][i % 5]
                    else:
                        preferred = {"A", "B"}
                        if len(order) == 1:
                            preferred.discard(order[0])
                        elif len(order) == 2:
                            preferred = {"finish" + order[-1]}
                        elif len(order) == 3:
                            preferred = {"finish" + order[0]}
                        weights = [6 if mode == "weighted" and a in preferred else 1 for a in choices]
                        action = rng.choices(choices, weights)[0]
                    assert action in choices
                    pending = dict(choices=choices, action=action, dispatch="not attempted")
                    # Leave time for the driver to return before task cancellation.
                    remaining_ms = (start + seconds - monotonic()) * 1000 - 50
                    if remaining_ms <= 0:
                        raise TimeoutError
                    page.set_default_timeout(min(3000, remaining_ms))
                    pending["dispatch"] = "unknown"
                    await page.get_by_role("button", name=action, exact=True).click()
                    if action == "reset":
                        order.clear()
                    elif action != "help":
                        order.append(action)
                    eligible = action.startswith("finish") and order in (
                        ["A", "B", "finishB", "finishA"], ["B", "A", "finishA", "finishB"])
                    pending.update(dispatch="confirmed", eligible=eligible)
                    label = await page.locator("#current").inner_text()
                    pending["label"] = label
                    value = await page.locator("#result").inner_text()
                    hits += eligible
                    wrong = mismatch(order, label, value)
                    failures += wrong and eligible
                    history.append([choices, action, label, value, eligible, wrong])
                    pending = None
        except (TimeoutError, BrowserTimeout):
            # Preserve completed observations. Exclude incomplete trials from comparisons.
            return dict(mode=mode, seed=seed, fault=fault, seconds=round(monotonic()-start, 3),
                        incomplete=True, pending=pending, eligible=hits, violations=failures, history=history)
        return dict(mode=mode, seed=seed, fault=fault, seconds=round(monotonic()-start, 3),
                    eligible=hits, violations=failures, history=history)


async def main():
    witness = ["A", "B", "finishB", "finishA"]
    assert not mismatch(witness, "B", "banana")
    assert mismatch(witness, "A", "apple")
    assert mismatch(witness, "B", "")
    async with async_playwright() as api:
        browser = await api.chromium.launch()
        try:
            for fault in ("clean", "A", "B"):
                for mode in ("fixed", "broad", "weighted"):
                    for seed in range(1, 6):
                        result = await trial(browser, mode, seed, fault)
                        print(json.dumps(result), flush=True)
                        if result.get("incomplete"):
                            raise SystemExit("Incomplete trial. Withhold comparison.")
        finally:
            await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
