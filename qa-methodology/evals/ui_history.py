"""Offline UI pilot. Run with Python 3.11+, Playwright and cached Chromium."""
import json
import random
from time import monotonic
from playwright.sync_api import sync_playwright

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


def trial(browser, mode, seed, fault):
    rng = random.Random(seed)
    with browser.new_context(offline=True, service_workers="block") as context:
        context.route("**/*", lambda route: route.abort())
        page = context.new_page()
        page.set_content(HTML)
        page.evaluate("value => window.fault = value", fault)
        history = []
        order = []
        expected = {"A": "apple", "B": "banana"}
        start = monotonic()
        hits = failures = 0
        for i in range(50):
            if monotonic() - start >= 60:
                break
            choices = page.locator("button:enabled").all_text_contents()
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
            page.get_by_role("button", name=action, exact=True).click(timeout=3000)
            if action == "reset":
                order.clear()
            elif action != "help":
                order.append(action)
            label = page.locator("#current").inner_text()
            value = page.locator("#result").inner_text()
            eligible = action.startswith("finish") and order in (
                ["A", "B", "finishB", "finishA"], ["B", "A", "finishA", "finishB"])
            hits += eligible
            wrong = bool(value and value != expected[label])
            failures += wrong and eligible
            history.append([choices, action, label, value, eligible, wrong])
        return dict(mode=mode, seed=seed, fault=fault, seconds=round(monotonic()-start, 3),
                    eligible=hits, violations=failures, history=history)


if __name__ == "__main__":
    with sync_playwright() as api:
        browser = api.chromium.launch()
        for fault in ("clean", "A", "B"):
            for mode in ("fixed", "broad", "weighted"):
                for seed in range(1, 6):
                    print(json.dumps(trial(browser, mode, seed, fault)), flush=True)
        browser.close()
