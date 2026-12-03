"""Tiny SVG helper used to draw the hand-placed UML diagrams (use case, sequence,
activity, design patterns). Coordinates are in pixels; rsvg-convert renders PNG."""
from xml.sax.saxutils import escape

INK = "#1E2A4A"
FILL = "#F3F6FB"
FONT = "Liberation Sans"
SCALE = 1.3  # text is drawn 30% larger than the layout units so it stays legible in print


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

    # ---------- primitives
    def raw(self, s):
        self.items.append(s)

    def rect(self, x, y, w, h, fill=FILL, stroke=INK, rx=0, sw=1.4, dash=None, opacity=1):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
                 f'fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def ellipse(self, cx, cy, rx, ry, fill=FILL, stroke=INK, sw=1.4):
        self.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def circle(self, cx, cy, r, fill="black", stroke="black", sw=1.4):
        self.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=13, anchor="middle", weight="normal", style="normal", fill="#1C2333", lh=1.25, halo=False):
        size = size * SCALE
        lines = s.split("\n")
        y0 = y - (len(lines) - 1) * size * lh / 2
        for i, ln in enumerate(lines):
            self.raw(f'<text x="{x}" y="{y0 + i * size * lh + size * 0.35:.1f}" font-family="{FONT}" font-size="{size}" '
                     f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="{fill}"'
                     + (' stroke="white" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if halo else '')
                     + f'>{escape(ln)}</text>')

    def line(self, pts, head=None, dash=None, stroke="#333333", sw=1.4, tail=None):
        p = " ".join(f"{x},{y}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        me = f' marker-end="url(#{head})"' if head else ""
        ms = f' marker-start="url(#{tail})"' if tail else ""
        self.raw(f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}{me}{ms}/>')

    def diamond(self, cx, cy, r=14, fill="#FFFFFF"):
        self.raw(f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>')

    def bar(self, x, y, w, h=7):
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="black"/>')

    def actor(self, cx, cy, label, scale=1.0):
        s = scale
        self.raw(f'<g stroke="{INK}" stroke-width="2.4" fill="none">'
                 f'<circle cx="{cx}" cy="{cy - 34 * s}" r="{11 * s}"/>'
                 f'<line x1="{cx}" y1="{cy - 23 * s}" x2="{cx}" y2="{cy + 8 * s}"/>'
                 f'<line x1="{cx - 19 * s}" y1="{cy - 12 * s}" x2="{cx + 19 * s}" y2="{cy - 12 * s}"/>'
                 f'<line x1="{cx}" y1="{cy + 8 * s}" x2="{cx - 15 * s}" y2="{cy + 33 * s}"/>'
                 f'<line x1="{cx}" y1="{cy + 8 * s}" x2="{cx + 15 * s}" y2="{cy + 33 * s}"/></g>')
        self.text(cx, cy + 52 * s, label, size=13, weight="bold")

    def state(self, cx, cy, w, h, label, fill=FILL, stroke=INK, size=12.5):
        self.rect(cx - w / 2, cy - h / 2, w, h, fill=fill, stroke=stroke, rx=14)
        self.text(cx, cy, label, size=size)

    # ---------- output
    def save(self, path):
        defs = f'''<defs>
<marker id="vee" markerWidth="12" markerHeight="12" refX="10" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#333" stroke-width="1.5"/></marker>
<marker id="solid" markerWidth="12" markerHeight="12" refX="10" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker>
<marker id="tri" markerWidth="18" markerHeight="18" refX="15" refY="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L15,8 L0,16 z" fill="white" stroke="{INK}" stroke-width="1.4"/></marker>
</defs>'''
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'{defs}<rect width="100%" height="100%" fill="white"/>' + "".join(self.items) + "</svg>")
        open(path, "w").write(svg)
