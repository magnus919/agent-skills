"""Render synthetic test inputs, outside the distributed skill. Requires rsvg-convert."""

import subprocess
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(exist_ok=True)
INK, MUTED, TEAL = "#162a40", "#415571", "#00695d"


def label(x, y, value, size=18, color=INK, weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>'


def block(x, y, w, h, color="#edf2f7"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{color}"/>'


def save(name, panels):
    content = ""
    for i, panel in enumerate(panels):
        content += (
            f'<g transform="translate({i * 330 + 10},10)">'
            + block(0, 0, 320, 260, "white")
            + panel
            + "</g>"
        )
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{330 * len(panels) + 10}" height="280" font-family="Arial"><rect width="100%" height="100%" fill="#dae3ed"/>{content}</svg>'
    subprocess.run(
        ["rsvg-convert", "-z", "1.5", "-o", str(OUT / f"{name}.png")],
        input=svg.encode(),
        check=True,
    )


save(
    "probe",
    [
        block(40, 42, 74, 74, "#ef3030")
        + '<circle cx="244" cy="190" r="35" fill="#2151de"/>'
        + label(44, 183, "LIME 83", 23)
    ],
)
for r in range(2):
    pairs = [
        [
            label(20, 42, "Team access", 24, INK, 700)
            + label(20, 84, "Mira · Editor")
            + block(18, 108, 284, 52)
            + label(32, 141, "Queued for delivery", 18, TEAL, 700)
            + label(20, 216, msg, 19, INK, 700)
            for msg in ["Member added", "View invitation"]
        ],
        [
            "".join(
                label(18, 36 + gap * i, txt, 17, INK, 700 if i == 0 else 400)
                for i, txt in enumerate(
                    [
                        "Unit        ETA        Bay",
                        "X3          09:10       C",
                        "Y2          09:12       D",
                        "T4          09:14       B",
                        "M9         09:17       A",
                    ]
                )
            )
            for gap in [42, 73]
        ],
        [
            label(20, 41, "Export invoices", 23, INK, 700)
            + label(20, 89, "Network interrupted")
            + block(20, 116, 280, 8)
            + block(20, 116, 164, 8, TEAL)
            + label(20, 157, "58 of 100 records")
            + label(20, 220, action, 18, TEAL, 700)
            for action in ["Resume export", "Preparing…"]
        ],
        [
            label(20, 45, "FIELD NOTES", 14, TEAL, 700)
            + label(20, 115, "Salt marshes", 31, INK, bold)
            + label(20, 156, "Life along the Atlantic coast")
            + label(20, 226, "Read essay", 17, TEAL, 700)
            for bold in [400, 700]
        ],
    ]
    for i, pair in enumerate(pairs):
        save(f"{i}-{r}", pair[::-1] if r else pair)
    save(
        f"4-{r}",
        [
            label(20, 45, "Library", 22, INK, 700)
            + label(20, 104, "Book returned", 26, TEAL, 700)
            + label(20, 149, "Return recorded at 11:20")
            + label(20, 220, "View receipt", 18, TEAL, 700)
        ],
    )
    save(
        f"5-{r}",
        [
            label(20, 46, "Verbindung verloren", 23, INK, 700)
            + label(20, 105, "Entwurf gespeichert")
            + block(20, 174, 128, 52, TEAL)
            + label(30, 207, "Schließen", 17, "white")
            + block(160, 174, 148, 52, TEAL)
            + label(168, 207, "Verbindung wiederherstellen", 18, "white")
        ],
    )

# Fresh, single-screen checks after the original comparison.
for number, (name, status, action) in enumerate(
    [
        ("Train ticket", "Reservation confirmed", "View ticket"),
        ("Store pickup", "Order ready", "Show pickup code"),
        ("Photo backup", "Offline · 12 remaining", "Try again"),
        ("Parcel tracking", "Waiting for courier", "Delivered"),
        ("Museum admission", "Two adults", "Download tickets"),
        ("Garden journal", "June · 6 entries", "Read journal"),
    ]
):
    save(
        f"new-{number}",
        [
            label(22, 45, name, 22, INK, 700)
            + label(22, 105, status, 20, INK, 700)
            + block(20, 176, 135 if number == 4 else 280, 52, TEAL)
            + label(32, 209, action, 18, "white", 700)
        ],
    )
