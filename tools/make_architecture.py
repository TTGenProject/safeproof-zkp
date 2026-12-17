"""Generate content/media/architecture.drawio: the SafeProof architecture as an illustrated flow, without formulas.

Actors (intermediary, reporter) stand on the left, apart from the system. The system has three planes:
the reporter's device (where evidence stays), supporting services, and the tamper-evident ledger.

Usage:  python tools/make_architecture.py
Then:   draw.io --export --format svg --output content/media/architecture.svg content/media/architecture.drawio
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import flowstyle  # noqa: E402
from flowstyle import *  # noqa: E402,F401,F403

flowstyle.SUBPX = 15
OUT = os.path.join(os.path.dirname(HERE), "content", "media", "architecture.drawio")
fl = Flow("safeproof-architecture", 2040, 980)
a = fl.arrow

ID_CARD = svg('<rect x="3" y="12" width="58" height="40" rx="6" fill="#fff" stroke="#374151" stroke-width="3.5"/>'
              '<circle cx="21" cy="28" r="7" fill="#9ca3af"/><path d="M9 46c1-9 6-12 12-12s11 3 12 12z" fill="#9ca3af"/>'
              '<path d="M38 24h16M38 32h16M38 40h12" stroke="#6b7280" stroke-width="3.5" stroke-linecap="round"/>')
DOC = svg('<path d="M12 4h28l14 14v42H12z" fill="#fff" stroke="#374151" stroke-width="3.5" stroke-linejoin="round"/>'
          '<path d="M40 4v14h14" fill="#e5e7eb" stroke="#374151" stroke-width="3.5" stroke-linejoin="round"/>'
          '<path d="M20 30h24M20 38h24M20 46h16" stroke="#6b7280" stroke-width="3.5" stroke-linecap="round"/>')
BADGE = svg('<rect x="10" y="4" width="44" height="56" rx="7" fill="#fff" stroke="#1d4ed8" stroke-width="3.5"/>'
            '<circle cx="32" cy="24" r="8" fill="#43a047"/><path d="M17 46c2-10 8-13 15-13s13 3 15 13z" fill="#43a047"/>'
            '<path d="M24 54l5 4 11-10" stroke="#1d4ed8" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
            "0 0 64 64")

PHONE = svg('<rect x="16" y="3" width="32" height="58" rx="6" fill="#1f2937"/><rect x="20" y="10" width="24" height="40" rx="2" fill="#e0f2fe"/><circle cx="32" cy="55" r="2.5" fill="#9ca3af"/>')

X = [470, 720, 970, 1220, 1470, 1720]     # column centres
S = 70

# ------------------------------------------------------------------ system planes
PX = 300
fl.band(PX, 20, 1540, 320, "#e6dcf5")      # ledger
fl.band(PX, 360, 1540, 190, "#d6e6fb")     # services
fl.band(PX, 568, 1540, 392, "#fbe0e0")     # device
for txt, yc in (("Ledger", 180), ("Services", 455), ("Device", 764)):
    fl.label(txt, 1868, yc - 8, 150, 34, size=28)


def item(img, cx, y, title, subtitle="", size=S, lab_h=56, pos="below"):
    """icon with its label below (default), above, or to the right, so arrows can reach the icon without crossing text"""
    fl.icon(img, cx - size / 2, y, size)
    text = f"<b>{title}</b>" + (sub(subtitle) if subtitle else "")
    if pos == "above":
        fl.label(text, cx - 95, y - 4 - lab_h, 190, lab_h, size=19, bold=False)
    elif pos == "right":
        fl.label(text, cx + size / 2 + 10, y + (size - lab_h) / 2, 210, lab_h, size=19, bold=False, align="left")
    else:
        fl.label(text, cx - 95, y + size + 4, 190, lab_h, size=19, bold=False)


# ledger
LY = 205
item(CA + "networking/Certificate_128x128.png", X[0], LY, "Registry root", "registered people", pos="above")
item(AZ + "other/Confidential_Ledger.svg", X[3], LY, "Verify and record", "ledger contract", pos="above")
item(AZ + "databases/Azure_Cosmos_DB.svg", X[4], LY, "Nullifier set", "one report per target")
item(CA + "general/Full_Folder_128x128.png", X[5], LY, "Commitment log", "blinded target, time")
item(AZ + "ai_machine_learning/Cognitive_Services_Decisions.svg", X[4], 30, "Threshold proof", "enough distinct reporters", pos="right")
# services
item(BADGE, X[0], 385, "Credential issuer", "checks personhood")
item(AZ + "security/Key_Vaults.svg", X[1], 430, "Key service", "blinds the target", pos="above")
# device rows
RY = (585, 705, 825)
SZ = 56
item(ID_CARD, X[0], RY[0], "Accused identifier", "email, handle", SZ, 52)
item(AZ + "security/Key_Vaults.svg", X[1], RY[0], "Blind the target", "oblivious tag", SZ, 52)
item(DOC, X[0], RY[1], "Evidence", "stays on the device", SZ, 52)
item(CA + "general/Lock_128x128.png", X[1], RY[1], "Commit", "salted fingerprint", SZ, 52)
item(BADGE, X[0], RY[2], "Credential", "registered person", SZ, 52)
item(CA + "general/Keys_128x128.png", X[1], RY[2], "Nullifier", "one report per target", SZ, 52)
item(SHIELD, X[3], 705, "Report proof", "one real person", 64, 52)

# plane icons next to the plane titles
for img, yc in ((AZ + "other/Confidential_Ledger.svg", 180), (AZ + "containers/Kubernetes_Services.svg", 455), (PHONE, 764)):
    fl.icon(img, 1893, yc - 66, 52)

# ------------------------------------------------------------------ actors (left)
fl.blob(0, 20, 262, 690, "#dff0df", 70)
fl.link(272, 20, 272, 720, "#9ca3af", 2)
fl.label("Actors", 20, 645, 220, 36, size=26, color="#2e6b3f")
fl.label("System", 292, 8, 160, 36, size=26, color="#1e3a8a", align="left")
fl.icon(CA + "people/Suit_Man_Green_128x128.png", 75, 30, 110)
fl.label("<b>Intermediary</b>" + sub("HR, Title IX, NGO"), 20, 142, 220, 56, size=21, bold=False)
fl.icon(CA + "people/Suit_Woman_Green_128x128.png", 75, 405, 110)
fl.label("<b>Reporter</b>" + sub("keeps the evidence"), 20, 520, 220, 56, size=21, bold=False)
a(130, 216, 130, 397, GREY, 3, dashed=True)
fl.label("consent-based<br>invitation", 148, 268, 122, 46, size=17, bold=False, color="#374151", align="left")

# ------------------------------------------------------------------ flows (every arrow starts and ends at an icon, never at a label)
a(225, 455, 425, 733, BLUE, 6, points=[(345, 733)])
for ry in RY:
    a(X[0] + 36, ry + 28, X[1] - 36, ry + 28, GREEN, 4)
a(X[1] + 36, RY[0] + 28, X[3] - 40, 722, GREEN, 4)
a(X[1] + 36, RY[1] + 28, X[3] - 40, 737, GREEN, 4)
a(X[1] + 36, RY[2] + 28, X[3] - 40, 752, GREEN, 4)
a(X[1], 508, X[1], 578, GREY, 3, dashed=True, both=True)       # blind with the key service
a(X[0], 380, X[0], 282, GREY, 3, dashed=True)                   # issuer admits people to the registry
a(X[0] + 40, 240, X[3] - 40, 240, GREY, 3, dashed=True)         # membership check
a(X[3], 700, X[3], 282, ORANGE, 6)                              # the report goes to the ledger contract
a(X[3] + 40, 240, X[4] - 40, 240, GREEN, 4)
a(X[4] + 40, 240, X[5] - 40, 240, GREEN, 4)
a(X[4], 199, X[4], 106, ORANGE, 5)                              # enough distinct reporters
a(X[4] - 40, 65, 182, 65, ORANGE, 5)                            # count only, to the intermediary

fl.label("membership check", 660, 203, 230, 26, size=17, bold=False, color="#374151")
fl.label("count only", 680, 26, 140, 24, size=17, bold=False, color="#374151")
fl.label("report", X[3] + 14, 520, 100, 24, size=17, bold=False, color="#374151", align="left")
fl.label("admits", X[0] + 14, 316, 90, 24, size=17, bold=False, color="#374151", align="left")

fl.step(1, 748, 514)
fl.step(2, 790, 676)
fl.step(3, 1090, 800)
fl.step(4, 1262, 470)
fl.step(5, 1290, 252)
fl.step(6, 1502, 112)
fl.step(7, 210, 215)

# legend (left column, under the actors)
for i, (col, txt, dash, w) in enumerate(((BLUE, "Reporter acts", False, 5), (GREEN, "Private data", False, 4), (ORANGE, "Proof and count", False, 5), (GREY, "Check, consent", True, 3))):
    y = 760 + i * 50
    fl.arrow(30, y, 90, y, col, w, dashed=dash)
    fl.label(txt, 104, y - 17, 190, 34, size=20, align="left", track=False)

fl.check()
fl.write(OUT)
