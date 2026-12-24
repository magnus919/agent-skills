"""Run against an operator-started llama-server on loopback. No remote provider."""

import base64
import hashlib
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SKILL = ROOT / "product-design-and-ux"
BASE = "bf9499f9dc647331ea49a0da259180398fe08b95"
DIR = Path(sys.argv[1])
TASKS = [
    "Has Mira gained access? Compare these footers.",
    "Dispatchers must compare all four arrivals at once. Which view works?",
    "Which view helps an operator recover after a network interruption?",
    "Which title treatment suits an essay? No house style has been approved.",
    "A book return has been confirmed. Does this screen need changing?",
    "Can German readers reconnect here on a narrow screen?",
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def ask(items):
    content = []
    for item in items:
        if isinstance(item, Path):
            encoded = base64.b64encode(item.read_bytes()).decode()
            content.append(
                {"type": "image_url", "image_url": {"url": "data:image/png;base64," + encoded}}
            )
        else:
            content.append({"type": "text", "text": item})
    body = {
        "model": "vision",
        "messages": [{"role": "user", "content": content}],
        "seed": 47,
        "temperature": 0,
        "max_tokens": 220,
        "cache_prompt": False,
    }
    data = json.dumps(body).encode()
    request = urllib.request.Request(
        "http://127.0.0.1:19483/v1/chat/completions", data, {"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request) as response:
        result = json.load(response)
    choice = result["choices"][0]
    return {
        "request": digest(data),
        "answer": choice["message"]["content"],
        "finish": choice["finish_reason"],
        "usage": result["usage"],
    }


def context(arm):
    texts = ["SKILL.md", "references/collaborative-design-decisions.md"]
    if arm == "A":
        return [
            subprocess.check_output(
                ["git", "show", BASE + ":product-design-and-ux/" + f], cwd=ROOT, text=True
            )
            for f in texts
        ]
    texts.append("references/visual-judgment.md")
    if arm == "D":
        return [(SKILL / f).read_text() for f in texts]
    if arm not in ("B", "C"):
        raise ValueError(arm)

    def original(f):
        return subprocess.check_output(
            ["git", "show", "f3c9b80d208a0090221f8a188253127cf60c2196:product-design-and-ux/" + f],
            cwd=ROOT,
            text=True,
        )

    items = [original(f) for f in texts]
    if arm == "C":
        items.append(original("references/visual-comparisons.md"))
        items.extend(
            DIR / f"example-{name}.png" for name in ("receipt", "report", "worklist", "import")
        )
        assert len(items) == 8
    return items


if __name__ == "__main__":
    if sys.argv[2] not in ("probe", "first", "confirm"):
        raise SystemExit("Expected probe, first or confirm")
    if sys.argv[2] == "probe":
        print(
            json.dumps(
                ask(
                    [
                        DIR / "probe.png",
                        "Name both shapes, colors and locations. Transcribe the label exactly.",
                    ]
                )
            )
        )
    else:
        for i in range(4) if sys.argv[2] == "first" else range(4, 6):
            for r in range(2):
                for arm in ("ABC", "BCA", "CAB")[(2 * i + r) % 3]:
                    pic = DIR / f"{i}-{r}.png"
                    prompt = (
                        TASKS[i]
                        + " Review only the final image. Identify the cue and consequence, recommend a change or restraint, give a condition that would reverse your view and a test. Use left/right when comparing. Under 95 words."
                    )
                    result = ask([*context(arm), pic, prompt])
                    print(
                        json.dumps(
                            dict(case=i, order=r, arm=arm, image=digest(pic.read_bytes()), **result)
                        ),
                        flush=True,
                    )
