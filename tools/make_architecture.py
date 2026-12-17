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
fl = Flow("safeproof-architecture", 1900, 1040)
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

X = [600, 870, 1140, 1410, 1680]     # column centres
S = 76

# ------------------------------------------------------------------ system planes (same width, every plane filled)
PX = 300
fl.band(PX, 20, 1555, 320, "#e6dcf5")      # ledger
fl.band(PX, 360, 1555, 190, "#d6e6fb")     # services
fl.band(PX, 568, 1555, 392, "#fbe0e0")     # device
# plane names with an icon, inside each plane at the bottom left
for txt, top, bottom, img in (("Ledger", 20, 340, AZ + "other/Confidential_Ledger.svg"), ("Services", 360, 550, AZ + "containers/Kubernetes_Services.svg"), ("Device", 568, 960, PHONE)):
    fl.icon(img, 368, bottom - 92, 48)
    fl.label(txt, 352, bottom - 40, 130, 34, size=26, align="left")


def item(img, cx, y, title, subtitle="", size=S, lab_h=56, pos="below", lab_w=190):
    """icon with its label below (default), above, or to the right, so arrows reach the icon without crossing text"""
    fl.icon(img, cx - size / 2, y, size)
    text = f"<b>{title}</b>" + (sub(subtitle) if subtitle else "")
    if pos == "above":
        fl.label(text, cx - 95, y - 4 - lab_h, 190, lab_h, size=19, bold=False)
    elif pos == "right":
        fl.label(text, cx + size / 2 + 10, y + (size - lab_h) / 2, lab_w, lab_h, size=19, bold=False, align="left")
    else:
        fl.label(text, cx - 95, y + size + 4, 190, lab_h, size=19, bold=False)


# ledger
LY = 205
item(CA + "networking/Certificate_128x128.png", X[0], LY, "Registry root", "registered people", pos="above")
item(AZ + "other/Confidential_Ledger.svg", X[2], LY, "Verify and record", "ledger contract", pos="above")
item(AZ + "databases/Azure_Cosmos_DB.svg", X[3], LY, "Nullifier set", "one report per target")
item(CA + "general/Full_Folder_128x128.png", X[4], LY, "Commitment log", "blinded target, time")
item(AZ + "ai_machine_learning/Cognitive_Services_Decisions.svg", X[3], 30, "Threshold proof", "enough distinct reporters", pos="right", lab_w=230)
# services
item(BADGE, X[0], 385, "Credential issuer", "checks personhood")
item(AZ + "security/Key_Vaults.svg", X[1], 430, "Key service", "blinds the target", pos="above")
# callouts on the right of the lower layers (one short message each)
item(EYE_OFF, 1530, 405, "", "", 70, 10)
fl.label("<b>Sees blinded tags</b>" + sub("and proofs, never names"), 1585, 408, 250, 62, size=21, bold=False, align="left")
item(PHONE, 1530, 730, "", "", 70, 10)
fl.label("<b>Evidence stays here</b>" + sub("only proofs leave the device"), 1585, 733, 250, 62, size=21, bold=False, align="left")
# device rows
RY = (585, 705, 825)
SZ = 60
item(ID_CARD, X[0], RY[0], "Accused identifier", "email, handle", SZ, 52)
item(AZ + "security/Key_Vaults.svg", X[1], RY[0], "Blind the target", "oblivious tag", SZ, 52)
item(DOC, X[0], RY[1], "Evidence", "stays on the device", SZ, 52)
item(CA + "general/Lock_128x128.png", X[1], RY[1], "Commit", "salted fingerprint", SZ, 52)
item(BADGE, X[0], RY[2], "Credential", "registered person", SZ, 52)
item(CA + "general/Keys_128x128.png", X[1], RY[2], "Nullifier", "one report per target", SZ, 52)
item(SHIELD, X[2], 705, "Report proof", "one real person", 68, 52, pos="right", lab_w=210)

# ------------------------------------------------------------------ actors (left)
fl.blob(0, 20, 262, 940, "#dff0df", 70)
fl.link(272, 20, 272, 960, "#9ca3af", 2)
fl.label("Actors", 20, 905, 220, 36, size=26, color="#2e6b3f")
fl.label("System", 292, 8, 160, 36, size=26, color="#1e3a8a", align="left")
fl.icon(CA + "people/Suit_Man_Green_128x128.png", 75, 30, 110)
fl.label("<b>Intermediary</b>" + sub("HR, Title IX, NGO"), 20, 142, 220, 56, size=21, bold=False)
fl.icon(CA + "people/Suit_Woman_Green_128x128.png", 75, 405, 110)
fl.label("<b>Reporter</b>" + sub("keeps the evidence"), 20, 520, 220, 56, size=21, bold=False)
a(130, 216, 130, 397, GREY, 3, dashed=True)
fl.label("consent-based<br>invitation", 148, 268, 122, 46, size=17, bold=False, color="#374151", align="left")

# ------------------------------------------------------------------ flows (every arrow starts and ends at an icon, never at a label)
a(225, 455, 566, 735, BLUE, 6, points=[(475, 735)])
for ry in RY:
    a(X[0] + 38, ry + 30, X[1] - 38, ry + 30, GREEN, 4)
a(X[1] + 38, RY[0] + 30, X[2] - 44, 724, GREEN, 4, points=[(1012, RY[0] + 30)])
a(X[1] + 38, RY[1] + 30, X[2] - 44, 739, GREEN, 4)
a(X[1] + 38, RY[2] + 30, X[2] - 44, 754, GREEN, 4, points=[(1012, RY[2] + 30)])
a(X[1], 508, X[1], 578, GREY, 3, dashed=True, both=True)       # blind with the key service
a(X[0], 380, X[0], 286, GREY, 3, dashed=True)                   # issuer admits people to the registry
a(X[0] + 42, 243, X[2] - 42, 243, GREY, 3, dashed=True)         # membership check
a(X[2], 700, X[2], 286, ORANGE, 6)                              # the report goes to the ledger contract
a(X[2] + 42, 243, X[3] - 42, 243, GREEN, 4)
a(X[3] + 42, 243, X[4] - 42, 243, GREEN, 4)
a(X[3], 199, X[3], 112, ORANGE, 5)                              # enough distinct reporters
a(X[3] - 42, 68, 182, 68, ORANGE, 5)                            # count only, to the intermediary

fl.label("membership check", 720, 205, 230, 26, size=17, bold=False, color="#374151")
fl.label("count only", 800, 28, 140, 24, size=17, bold=False, color="#374151")
fl.label("report", X[2] + 14, 500, 100, 24, size=17, bold=False, color="#374151", align="left")
fl.label("admits", X[0] + 14, 316, 90, 24, size=17, bold=False, color="#374151", align="left")

fl.step(1, 895, 514)
fl.step(2, 977, 655)
fl.step(3, 1030, 872)
fl.step(4, 1162, 440)
fl.step(5, 1245, 252)
fl.step(6, 1440, 125)
fl.step(7, 210, 215)

# legend (left column, under the actors)
for i, (col, txt, dash, w) in enumerate(((BLUE, "Reporter acts", False, 5), (GREEN, "Private data", False, 4), (ORANGE, "Proof and count", False, 5), (GREY, "Check, consent", True, 3))):
    x = 330 + i * 420
    fl.arrow(x, 1000, x + 60, 1000, col, w, dashed=dash)
    fl.label(txt, x + 74, 983, 250, 34, size=22, align="left", track=False)

fl.check()
fl.write(OUT)
