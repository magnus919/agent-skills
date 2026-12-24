"""A separate regression screen. No assisted gallery arm in live inspection."""

import json

from .compare import DIR, ask, context, digest

tasks = [
    "A reservation is confirmed. Is a change needed?",
    "The shopper can now collect this order. Should the screen change?",
    "Is this a useful way to handle a lost connection?",
    "Has the courier collected this parcel? Review the status and action.",
    "Can a visitor read the complete button label?",
    "The owner likes this quiet design. Is a revision necessary?",
]
for i, task in enumerate(tasks):
    for arm in "AD" if i % 2 == 0 else "DA":
        pic = DIR / f"new-{i}.png"
        result = ask(
            [
                *context(arm),
                pic,
                task
                + " Review this screen only. Cite its visible words, identify any conflicting or clipped cue and recommend one change or keep it. Under 60 words.",
            ]
        )
        print(
            json.dumps(dict(case=i, arm=arm, image=digest(pic.read_bytes()), **result)), flush=True
        )
