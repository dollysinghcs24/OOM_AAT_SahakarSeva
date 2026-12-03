"""Design patterns used in SahakarSeva: Publisher-Subscriber and Client-Dispatcher-Server."""
from svgkit import Svg, INK

s = Svg(1440, 660)

def cls(x, y, w, title, ops, stereo=None, fill="#F3F6FB", head="#DCE6F2"):
    hh = 54 if stereo else 34
    h = hh + 12 + 22 * len(ops)
    s.rect(x, y, w, h, fill=fill, stroke=INK)
    s.rect(x, y, w, hh, fill=head, stroke=INK)
    if stereo:
        s.text(x + w / 2, y + 16, stereo, size=11.5, style="italic")
        s.text(x + w / 2, y + 38, title, size=13, weight="bold")
    else:
        s.text(x + w / 2, y + 17, title, size=13, weight="bold")
    for i, op in enumerate(ops):
        s.text(x + 10, y + hh + 17 + 22 * i, op, size=11.5, anchor="start")
    return (x, y, w, h)

# ---------------- panel 1: Publisher-Subscriber
s.rect(15, 15, 700, 630, fill="#FCFCFE", stroke="#9AA5B8", rx=10, dash="6,4")
s.text(365, 45, "(a) Publisher–Subscriber: booking notifications", size=15, weight="bold")
bc = cls(40, 90, 230, "BookingController", ["+ assign(w : Worker)", "+ close()"])
hub = cls(380, 90, 310, "NotificationHub", ["- subscribers : List<Subscriber>", "+ subscribe(s : Subscriber)", "+ publish(e : BookingEvent)"], stereo="«publisher»")
s.line([(270, 130), (380, 130)], head="vee", dash="7,5")
s.text(325, 116, "publish()", size=11.5, style="italic")
sub = cls(380, 300, 310, "Subscriber", ["+ onEvent(e : BookingEvent)"], stereo="«interface»", fill="#FFFFFF", head="#EEF1F7")
s.line([(535, 90 + hub[3]), (535, 300)], head="vee")
s.text(545, 272, "notifies 0..*", size=11.5, anchor="start", style="italic")
for name, x in [("CustomerApp", 30), ("WorkerApp", 200), ("AdminDashboard", 370), ("SmsGateway", 540)]:
    cls(x, 490, 160, name, ["+ onEvent(e)"])
    s.line([(x + 80, 490), (x + 80, 450), (535, 450), (535, 300 + sub[3])], dash="7,5", head="tri")
s.text(365, 612, "New channels (e.g. WhatsApp) subscribe without changing BookingController.", size=12, style="italic", fill="#444")

# ---------------- panel 2: Client-Dispatcher-Server
s.rect(735, 15, 690, 630, fill="#FCFCFE", stroke="#9AA5B8", rx=10, dash="6,4")
s.text(1080, 45, "(b) Client–Dispatcher–Server: worker matching", size=15, weight="bold")
cl = cls(760, 90, 250, "BookingController", ["+ requestWorkers(type, pin)"], stereo="«client»")
dp = cls(1100, 90, 305, "MatchingDispatcher", ["- registry : Map<pincode, Server>", "+ register(pin, s : Server)", "+ locateServer(pin) : Server"], stereo="«dispatcher»")
s.line([(1010, 135), (1100, 135)], head="solid")
s.text(1055, 120, "1: locate", size=11.5, style="italic")
for name, x in [("Basavanagudi Labour\nCooperative Society", 760), ("Jayanagar Labour\nCooperative Society", 1100)]:
    w = 305 if x > 900 else 280
    s.rect(x, 400, w, 128, fill="#FFF7EC", stroke="#8A4B08")
    s.rect(x, 400, w, 30, fill="#FCE3C2", stroke="#8A4B08")
    s.text(x + w / 2, 415, "«server»", size=11.5, style="italic")
    s.text(x + w / 2, 456, name, size=12.5, weight="bold")
    s.text(x + 10, 506, "+ findWorkers(type) : List<Worker>", size=11.5, anchor="start")
s.line([(1252, 400), (1252, 90 + dp[3])], head="vee", dash="7,5")
s.text(1262, 345, "register(pin)", size=11.5, anchor="start", style="italic")
s.line([(900, 400), (900, 350), (1180, 350), (1180, 90 + dp[3])], head="vee", dash="7,5")
s.line([(790, 90 + cl[3]), (790, 400)], head="solid")
s.text(800, 290, "2: findWorkers()\n(direct channel)", size=11.5, anchor="start", style="italic")
s.text(1080, 612, "A new society only registers itself; clients never hard-code addresses.", size=12, style="italic", fill="#444")
s.save("png/patterns_diagram.svg")
