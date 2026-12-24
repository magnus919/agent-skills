"""Contrast neighboring descriptions in a local routing probe, separate from output evals."""

import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
names = ["brand-designer", "frontend-engineering", "product-design-and-ux", "web-accessibility"]
prompts = [
    "Why does this checkout screen feel off? Review its visual hierarchy.",
    "Compare the information density of two approved product screens.",
    "Critique this loading feedback and the way the screen communicates progress.",
    "Make it premium.",
    "Draw a new corporate mark and define our brand identity.",
    "Implement the approved card in CSS.",
    "Audit this page against WCAG.",
]


def description(name):
    import yaml

    return yaml.safe_load((ROOT / name / "SKILL.md").read_text().split("---", 2)[1])["description"]


if __name__ == "__main__":
    for reverse in (False, True):
        choices = names[::-1] if reverse else names
        catalog = "\n".join(
            f"{i}: {n} {description(n)}" if "--names" in sys.argv else f"{i}: {description(n)}"
            for i, n in enumerate(choices)
        )
        for p in prompts:
            prompt = f"Choose the most specific matching skill by number. Use 4 if clarification is needed.\n{catalog}\nRequest: {p}"
            data = {
                "model": "review",
                "messages": [{"role": "user", "content": prompt}],
                "cache_prompt": False,
                "seed": 47,
                "temperature": 0,
                "max_tokens": 4,
                "grammar": "root ::= [01234]",
                "chat_template_kwargs": {"enable_thinking": False},
            }
            req = urllib.request.Request(
                "http://127.0.0.1:19484/v1/chat/completions",
                json.dumps(data).encode(),
                {"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req) as resp:
                answer = json.load(resp)["choices"][0]["message"]["content"]
            print(json.dumps([reverse, p, ([*choices, "clarify"])[int(answer)]]), flush=True)
