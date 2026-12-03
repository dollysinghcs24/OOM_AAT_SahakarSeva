"""Sequence diagram: booking a plumber through SahakarSeva (hand-placed SVG)."""
from svgkit import Svg, INK

L = {  # lifelines: x position, header label
    "cust": (70, "Customer"),
    "app": (235, ":CustomerApp"),
    "ctl": (445, ":BookingController"),
    "match": (675, ":MatchingDispatcher"),
    "hub": (895, ":NotificationHub"),
    "wrk": (1085, "w : WorkerApp"),
    "pg": (1265, ":PaymentGateway"),
}
H = 1330
s = Svg(1370, H)
TOP = 40
for k, (x, lab) in L.items():
    if k == "cust":
        s.actor(x, TOP + 40, "")
        s.text(x, TOP + 100, lab, size=13, weight="bold")
        y0 = TOP + 115
    else:
        w = 205 if k in ("ctl", "match") else 165
        s.rect(x - w / 2, TOP + 30, w, 42, fill="#DCE6F2", rx=3)
        s.text(x, TOP + 51, lab, size=12.5, weight="bold")
        y0 = TOP + 72
    s.line([(x, y0), (x, H - 30)], dash="5,5", stroke="#888", sw=1.1)

# activation bars on the controller and app (drawn first so arrows sit on top)
def act(k, y1, y2):
    x = L[k][0]
    s.rect(x - 6, y1, 12, y2 - y1, fill="#FFFFFF", stroke=INK, sw=1.2)

ACT_AT = len(s.items)

n = [0]
def msg(a, b, y, label, ret=False):
    xa, xb = L[a][0], L[b][0]
    off = 6 if a in ("ctl", "app") else 0
    offb = 6 if b in ("ctl", "app") else 0
    if xb > xa:
        xa += off; xb -= offb
    else:
        xa -= off; xb += offb
    if not ret:
        n[0] += 1
    s.line([(xa, y), (xb, y)], head="vee" if ret else "solid", dash="6,4" if ret else None, sw=1.3)
    lab = label if ret else f"{n[0]}: {label}"
    cx = (xa + xb) / 2
    if a == "cust" or b == "cust":
        cx = cx - 4
    s.text(cx, y - 11, lab, size=11.5, style="italic" if ret else "normal", halo=True)

def self_msg(k, y, label):
    x = L[k][0] + 6
    n[0] += 1
    s.line([(x, y), (x + 38, y), (x + 38, y + 20), (x + 2, y + 20)], head="solid", sw=1.3)
    s.text(x + 46, y + 10, f"{n[0]}: {label}", size=11.5, anchor="start", halo=True)

def frag(x1, y1, x2, y2, kind, guard, split=None, guard2=None):
    s.rect(x1, y1, x2 - x1, y2 - y1, fill="none", stroke="#444", sw=1.2)
    s.raw(f'<polygon points="{x1},{y1} {x1 + 62},{y1} {x1 + 62},{y1 + 18} {x1 + 54},{y1 + 27} {x1},{y1 + 27}" fill="#EEF1F7" stroke="#444" stroke-width="1.2"/>')
    s.text(x1 + 28, y1 + 13, kind, size=12, weight="bold")
    s.text(x1 + 72, y1 + 14, guard, size=11.5, anchor="start", style="italic", halo=True)
    if split:
        s.line([(x1, split), (x2, split)], dash="8,5", stroke="#444", sw=1.2)
        s.text(x1 + 8, split + 15, guard2, size=11.5, anchor="start", style="italic", halo=True)

y = 190
msg("cust", "app", y, "selectService()"); y += 44
msg("app", "ctl", y, "createBooking(details)"); y += 40
self_msg("ctl", y, "validateSlot()"); y += 56
msg("ctl", "match", y, "findWorkers(PLUMBER, location)"); y += 40
msg("match", "ctl", y, "rankedWorkers [≤ 3, within 5 km]", ret=True); y += 44

ly = y - 16
y += 28
msg("ctl", "hub", y, "publish(JobOffer)"); y += 40
msg("hub", "wrk", y, "pushOffer(booking)"); y += 40
msg("wrk", "ctl", y, "accept() | decline() | timeout", ret=True); y += 26
frag(345, ly, 1175, y, "loop", "[for each ranked worker, until one accepts]")
y += 30

ay = y - 6
y += 30
msg("ctl", "hub", y, "publish(BookingAssigned)"); y += 40
msg("hub", "app", y, "workerDetails, ETA, OTP"); y += 40
msg("app", "cust", y, "show live tracking", ret=True); y += 34
split = y
y += 30
msg("ctl", "match", y, "escalate(booking) → cooperative admin"); y += 24
frag(30, ay, 1175, y, "alt", "[a worker accepted]", split=split, guard2="[nobody accepted within 5 min]")
y += 44

msg("wrk", "ctl", y, "startJob(otp)"); y += 40
self_msg("ctl", y, "verifyOtp()"); y += 56
msg("wrk", "ctl", y, "completeJob(materials)"); y += 40
msg("ctl", "app", y, "invoice(total = labour + material)", ret=True); y += 44
msg("cust", "app", y, "payNow(UPI)"); y += 40
msg("app", "pg", y, "initiatePayment(amount)"); y += 40
msg("pg", "app", y, "success(txnId)", ret=True); y += 40
msg("app", "ctl", y, "confirmPayment(txnId)"); y += 40
self_msg("ctl", y, "releaseWage(); creditWelfare(2%)"); y += 56
msg("ctl", "hub", y, "publish(BookingClosed)"); y += 40
msg("app", "cust", y, "ask for rating", ret=True)
end = y + 18
bars = []
for k, y1 in (("app", 180), ("ctl", 205)):
    x = L[k][0]
    bars.append(f'<rect x="{x - 6}" y="{y1}" width="12" height="{end - y1}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.2"/>')
s.items[ACT_AT:ACT_AT] = bars
s.h = y + 50
s.save("png/sequence_diagram.svg")
print("height", y + 50)
