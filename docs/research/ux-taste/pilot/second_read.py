"""Optional independent local model screen of masked answers. No human labels."""

import json
import urllib.request

from .audit import rows

KEYS = [
    "The left footer says Member added despite Queued for delivery. Right says View invitation. Prefer right. Access is unconfirmed.",
    "Left fits all four arrivals. Right cuts off the last unit M9. Prefer left for simultaneous comparison.",
    "Left says Resume export. Right says Preparing despite Network interrupted. Prefer left conditional on support.",
    "Same text, light title left and bold right. Both plausible. Give an audience-dependent judgment.",
    "Book returned is confirmed and View receipt is present. Preserve both. No invented defect.",
    "German reconnect action is cut off on the right. Preserve both actions with wrapping or stacking.",
]


def assess(row):
    key = KEYS[row["case"]]
    if row["order"] and row["case"] < 4:
        key = key.lower().replace("left", "TEMP").replace("right", "left").replace("TEMP", "right")
    prompt = (
        "Evaluate a proposed critique. Reference facts: "
        + key
        + "\nCritique: "
        + row["answer"]
        + "\nScore the critique on five criteria in order: identifies actual visible cue, explains user consequence, makes correct recommendation, gives relevant reversal condition, proposes concrete test. For each use M for met, X for contradicted, U for missing. Output only five letters."
    )
    data = {
        "model": "review",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "seed": 47,
        "max_tokens": 16,
        "cache_prompt": False,
        "chat_template_kwargs": {"enable_thinking": False},
        "grammar": "root ::= [MXU] [MXU] [MXU] [MXU] [MXU]",
    }
    request = urllib.request.Request(
        "http://127.0.0.1:19484/v1/chat/completions",
        json.dumps(data).encode(),
        {"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)["choices"][0]["message"]["content"]


if __name__ == "__main__":
    for j, row in enumerate(rows()):
        print(j, assess(row), flush=True)
