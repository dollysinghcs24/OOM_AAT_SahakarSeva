"""Activity diagram with swimlanes: booking to closure (hand-placed SVG)."""
from svgkit import Svg

W, H = 1160, 1420
s = Svg(W, H)
lanes = ["Customer", "SahakarSeva System", "Worker", "Cooperative Admin"]
LW = (W - 40) / 4
X = [20 + LW * i + LW / 2 for i in range(4)]   # lane centres
for i, name in enumerate(lanes):
    x = 20 + LW * i
    s.rect(x, 20, LW, H - 40, fill="#FAFBFE" if i % 2 == 0 else "#FFFFFF", stroke="#1E2A4A", sw=1.4)
    s.rect(x, 20, LW, 44, fill="#DCE6F2", stroke="#1E2A4A", sw=1.4)
    s.text(x + LW / 2, 42, name, size=14, weight="bold")

AW, AH = 210, 54
def act(lane, y, label):
    s.state(X[lane], y, AW, AH, label, size=12.5)
    return (X[lane], y)

def dec(lane, y):
    s.diamond(X[lane], y, 20)
    return (X[lane], y)

def arrow(pts, label=None, lx=None, ly=None, anchor="start"):
    s.line(pts, head="solid", sw=1.4)
    if label:
        s.text(lx, ly, label, size=11.5, style="italic", anchor=anchor, halo=True)

C, S, Wk, A = 0, 1, 2, 3
top, bot = AH / 2, AH / 2
# ---- start
s.circle(X[C], 100, 11)
a1 = act(C, 175, "Choose service, slot\nand address")
arrow([(X[C], 111), (X[C], 175 - top)])
a2 = act(S, 175, "Estimate fare and\ncheck slot")
arrow([(X[C] + AW / 2, 175), (X[S] - AW / 2, 175)])
d1 = dec(S, 262)
arrow([(X[S], 175 + bot), (X[S], 242)])
# slot not free -> customer picks again
arrow([(X[S] - 20, 262), (X[C], 262), (X[C], 175 + bot)], "[slot full] pick another", X[C] + 10, 252)
a3 = act(S, 345, "Find verified workers\nwithin 5 km")
arrow([(X[S], 282), (X[S], 345 - top)], "[slot free]", X[S] + 8, 300)
a4 = act(S, 440, "Offer job to next\nnearest worker")
arrow([(X[S], 345 + bot), (X[S], 440 - top)])
w1 = act(Wk, 440, "Review job offer\n(60 s to respond)")
arrow([(X[S] + AW / 2, 440), (X[Wk] - AW / 2, 440)])
d2 = dec(Wk, 528)
arrow([(X[Wk], 440 + bot), (X[Wk], 508)])
d3 = dec(S, 528)
arrow([(X[Wk] - 20, 528), (X[S] + 20, 528)], "[declined / timeout]", (X[S] + X[Wk]) / 2, 518, "middle")
# loop back to offer next worker
arrow([(X[S] - 20, 528), (X[S] - 150, 528), (X[S] - 150, 440), (X[S] - AW / 2, 440)], "[offers < 3]", X[S] - 138, 546, "start")
ad = act(A, 528, "Assign a worker\nmanually")
s.raw(f'<path d="M{X[S]},548 L{X[S]},575 L{X[Wk]-9},575 A9,9 0 0 1 {X[Wk]+9},575 L{X[A]},575 L{X[A]},{528 + bot + 2}" fill="none" stroke="#333333" stroke-width="1.4" marker-end="url(#solid)"/>')
s.text(X[S] + 30, 562, "[3 offers failed] escalate", size=11.5, style="italic", anchor="start")
a5 = act(S, 650, "Confirm booking,\nshare worker and OTP")
arrow([(X[Wk], 548), (X[Wk], 605), (X[S] + 40, 605), (X[S] + 40, 650 - top)], "[accepted]", X[Wk] + 8, 595)
arrow([(X[A], 528 - top), (X[A], 490), (X[A] + 120, 490), (X[A] + 120, 650), (X[S] + AW / 2, 650)])
w2 = act(Wk, 745, "Travel to the\naddress")
arrow([(X[S], 650 + bot), (X[S], 698), (X[Wk], 698), (X[Wk], 745 - top)])
c2 = act(C, 830, "Share OTP with\nthe worker")
arrow([(X[Wk] - AW / 2, 745), (X[C], 745), (X[C], 830 - top)])
d4 = dec(S, 830)
arrow([(X[C] + AW / 2, 830), (X[S] - 20, 830)])
arrow([(X[S], 850), (X[S], 880), (X[C] - 60, 880), (X[C] - 60, 830), (X[C] - AW / 2, 830)], "[OTP wrong]", X[C] - 40, 897, "start")
w3 = act(Wk, 930, "Do the job, add\nmaterials used")
arrow([(X[S] + 20, 830), (X[Wk], 830), (X[Wk], 930 - top)], "[OTP valid]", X[S] + 30, 820)
a6 = act(S, 1010, "Generate invoice")
arrow([(X[Wk], 930 + bot), (X[Wk], 975), (X[S], 975), (X[S], 1010 - top)])
c3 = act(C, 1090, "Pay by UPI,\ncard or cash")
arrow([(X[S], 1010 + bot), (X[S], 1050), (X[C], 1050), (X[C], 1090 - top)])
d5 = dec(S, 1090)
arrow([(X[C] + AW / 2, 1090), (X[S] - 20, 1090)])
arrow([(X[S] + 20, 1090), (X[S] + 70, 1090), (X[S] + 70, 1136), (X[C] + 40, 1136), (X[C] + 40, 1090 + bot)], "[failed] retry", X[S] + 78, 1110, "start")
# fork
s.bar(X[C] - 60, 1170, X[A] - X[C] + 120)
arrow([(X[S], 1110), (X[S], 1170)], "[paid]", X[S] + 8, 1150)
f1 = act(C, 1240, "Rate the worker")
f2 = act(S, 1240, "Release wage and\ncredit 2% welfare")
f3 = act(A, 1240, "Update society\ndashboard")
for xx in (X[C], X[S], X[A]):
    arrow([(xx, 1177), (xx, 1240 - top)])
s.bar(X[C] - 60, 1310, X[A] - X[C] + 120)
for xx in (X[C], X[S], X[A]):
    arrow([(xx, 1240 + bot), (xx, 1310)])
arrow([(X[S], 1317), (X[S], 1350)])
s.circle(X[S], 1362, 12, fill="white")
s.circle(X[S], 1362, 7)
s.save("png/activity_diagram.svg")
