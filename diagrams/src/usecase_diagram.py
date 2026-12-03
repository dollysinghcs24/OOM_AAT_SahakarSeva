"""Use case diagram for SahakarSeva (hand-placed SVG)."""
from svgkit import Svg

s = Svg(1120, 1340)
# system boundary
s.rect(235, 40, 650, 1150, fill="#FAFBFE", rx=16, sw=1.8)
s.text(560, 68, "SahakarSeva – Cooperative Gig Services Platform", size=16, weight="bold")

E = {}
def uc(key, cx, cy, label, rx=118, ry=34):
    E[key] = (cx, cy, rx, ry)
    s.ellipse(cx, cy, rx, ry)
    s.text(cx, cy, label, size=13)

A, B = 420, 715
uc("login", A, 135, "Register / Login\n(OTP)")
uc("book", A, 250, "Book a Service")
uc("track", A, 360, "Track Booking")
uc("pay", A, 480, "Pay & Get Invoice")
uc("rate", A, 575, "Rate & Review")
uc("emerg", B, 135, "Book Emergency\nService")
uc("match", B, 300, "Match Nearest\nVerified Worker")
uc("wreg", A, 700, "Register as Worker")
uc("accept", A, 805, "Accept / Decline Job")
uc("status", A, 910, "Update Job Status\n(OTP to start)")
uc("earn", A, 1015, "View Earnings &\nWelfare Balance")
uc("claim", A, 1120, "Claim Insurance")
uc("cert", B, 640, "Upload Skill\nCertificate")
uc("verify", B, 755, "Verify Worker")
uc("assign", B, 985, "Assign Job Manually")
uc("dispute", B, 870, "Resolve Dispute")
uc("dash", B, 1100, "Federation Dashboard\n& Demand Forecast")

def edge_pt(k, tx, ty):
    cx, cy, rx, ry = E[k]
    dx, dy = tx - cx, ty - cy
    t = 1 / ((dx / rx) ** 2 + (dy / ry) ** 2) ** 0.5
    return cx + dx * t, cy + dy * t

def assoc(actor_xy, k):
    ax, ay = actor_xy
    cx, cy, rx, ry = E[k]
    tip = (cx - rx, cy) if ax < cx else (cx + rx, cy)
    s.line([(ax, ay), tip], stroke="#333", sw=1.3)

def dep(a, b, label, via=None):
    bx, by = E[b][0], E[b][1]
    ax, ay = E[a][0], E[a][1]
    if via:
        p1 = edge_pt(a, *via[0]); p2 = edge_pt(b, *via[-1])
        pts = [p1] + via + [p2]
        mx, my = via[0][0] + 10, (via[0][1] + via[-1][1]) / 2
    else:
        p1 = edge_pt(a, bx, by); p2 = edge_pt(b, ax, ay)
        pts = [p1, p2]
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 - 10
    s.line(pts, head="vee", dash="7,5", sw=1.3)
    s.text(mx, my, label, size=11.5, style="italic", anchor="middle" if not via else "start")

# actors
cust, work = (110, 330), (110, 900)
adm, fed, pg, ins = (1020, 880), (1020, 1090), (1020, 490), (1020, 1250)
s.actor(*cust, "Customer"); s.actor(*work, "Worker")
s.actor(*pg, "Payment\nGateway"); s.actor(*adm, "Cooperative\nAdmin")
s.actor(*fed, "Federation\nOfficer")
s.actor(*ins, "Insurance\nProvider")

for k in ["login", "book", "track", "pay", "rate"]:
    assoc((cust[0] + 22, cust[1] - 12), k)
for k in ["wreg", "accept", "status", "earn", "claim"]:
    assoc((work[0] + 22, work[1] - 12), k)
for k in ["assign", "verify", "dispute"]:
    assoc((adm[0] - 22, adm[1] - 12), k)
assoc((fed[0] - 22, fed[1] - 12), "dash")
assoc((pg[0] - 22, pg[1] - 12), "pay")
s.line([(ins[0] - 22, ins[1] - 12), (A + 118, 1120)], stroke="#333", sw=1.3)

dep("book", "match", "«include»")
dep("emerg", "book", "«extend»")
dep("wreg", "cert", "«include»")
dep("wreg", "verify", "«include»")

s.save("png/usecase_diagram.svg")
