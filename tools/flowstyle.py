"""Illustrated flow style for draw.io figures (flat icons, slanted translucent planes, thick coloured flows).

Used by make_zksla_flow.py (article) and generate_washout_flow.py (patent). The same file lives in
article/advance/long/tools and patent/tools; keep them identical.
`Flow.check()` reports every arrow that passes within a few pixels of a text label.
"""
import base64
import html
import os
import re

BLUE, RED, GREY, GREEN, ORANGE = "#0b8fd9", "#e0262e", "#6b7280", "#2e9e6b", "#e08a00"
INK = "#1f2933"
F = f"fontFamily=Helvetica;fontColor={INK};"
CA, AZ, MS = "img/lib/clip_art/", "img/lib/azure2/", "img/lib/mscae/"


def svg(markup, box="0 0 64 64"):
    raw = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{markup}</svg>'
    return "data:image/svg+xml," + base64.b64encode(raw.encode()).decode()


THERMO = svg('<rect x="24" y="5" width="16" height="38" rx="8" fill="#fff" stroke="#374151" stroke-width="4"/>'
             '<circle cx="32" cy="48" r="11" fill="#ef4444" stroke="#374151" stroke-width="4"/>'
             '<rect x="29" y="18" width="6" height="30" rx="3" fill="#ef4444"/>'
             '<path d="M45 13h8M45 21h6M45 29h8" stroke="#374151" stroke-width="3" stroke-linecap="round"/>')
WATCH = svg('<rect x="22" y="2" width="20" height="16" rx="3" fill="#9ca3af"/><rect x="22" y="46" width="20" height="16" rx="3" fill="#9ca3af"/>'
            '<rect x="12" y="14" width="40" height="36" rx="10" fill="#1f2937"/><rect x="16" y="18" width="32" height="28" rx="7" fill="#e0f2fe"/>'
            '<path d="M32 24v9l6 4" stroke="#1f2937" stroke-width="3" fill="none" stroke-linecap="round"/>')
GLUCOSE = svg('<path d="M32 5C32 5 13 28 13 40a19 19 0 0 0 38 0C51 28 32 5 32 5z" fill="#ef4444" stroke="#991b1b" stroke-width="3"/>'
              '<path d="M23 40a9 9 0 0 0 9 9" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
PERSON = svg('<circle cx="32" cy="19" r="13" fill="#43a047"/><path d="M8 60c0-15 11-24 24-24s24 9 24 24z" fill="#43a047"/>')
SHIELD = svg('<path d="M32 3l25 9v18c0 17-11 27-25 31C18 57 7 47 7 30V12z" fill="#1e3a8a" stroke="#1d4ed8" stroke-width="2"/>'
             '<circle cx="32" cy="27" r="7.5" fill="#fff"/><rect x="28.5" y="32" width="7" height="15" rx="2" fill="#fff"/>')
EYE_OFF = svg('<path d="M3 32C12 17 22 11 32 11s20 6 29 21c-9 15-19 21-29 21S12 47 3 32z" fill="#fff" stroke="#374151" stroke-width="4"/>'
              '<circle cx="32" cy="32" r="9" fill="#374151"/><path d="M9 57L55 7" stroke="#e0262e" stroke-width="6" stroke-linecap="round"/>')
CLOUD = svg('<path d="M26 58a16 16 0 0 1-2-31.8A21 21 0 0 1 64 18a18 18 0 0 1 24 20 14 14 0 0 1-3 20z" fill="#c9d6e6" stroke="#93a8c4" stroke-width="2"/>'
            '<g stroke="#4b5563" stroke-width="2"><rect x="34" y="20" width="32" height="12" rx="2" fill="#6b7280"/>'
            '<rect x="34" y="34" width="32" height="12" rx="2" fill="#6b7280"/><rect x="34" y="48" width="32" height="12" rx="2" fill="#6b7280"/></g>'
            '<g><circle cx="41" cy="26" r="2.2" fill="#ef4444"/><circle cx="48" cy="26" r="2.2" fill="#22c55e"/><circle cx="55" cy="26" r="2.2" fill="#3b82f6"/>'
            '<circle cx="41" cy="40" r="2.2" fill="#ef4444"/><circle cx="48" cy="40" r="2.2" fill="#22c55e"/><circle cx="55" cy="40" r="2.2" fill="#3b82f6"/>'
            '<circle cx="41" cy="54" r="2.2" fill="#ef4444"/><circle cx="48" cy="54" r="2.2" fill="#22c55e"/><circle cx="55" cy="54" r="2.2" fill="#3b82f6"/></g>',
            "0 0 100 70")


SUBPX = 13


def sub(text):
    """Grey second line for a label."""
    return f'<br><span style="font-weight:normal;font-size:{SUBPX}px;color:#4b5563">{text}</span>'


class Flow:
    def __init__(self, name, w, h):
        self.name, self.w, self.h = name, w, h
        self.cells, self.n = [], 0
        self.texts, self.segs = [], []

    def nid(self, p="c"):
        self.n += 1
        return f"{p}{self.n}"

    def vertex(self, value, style, x, y, w, h):
        i = self.nid()
        self.cells.append(f'<mxCell id="{i}" value="{html.escape(value, quote=True)}" style="{style}" vertex="1" parent="1">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def icon(self, img, x, y, size):
        return self.vertex("", f"shape=image;html=1;aspect=fixed;imageAspect=0;verticalLabelPosition=bottom;image={img};", x, y, size, size)

    def label(self, text, x, y, w, h=26, size=18, bold=True, color=INK, align="center", italic=False, track=True):
        st = (f"text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;{F}fontSize={size};"
              f"fontStyle={(1 if bold else 0) + (2 if italic else 0)};align={align};verticalAlign=middle;fontColor={color};")
        if track:
            lines = [re.sub(r"<[^>]+>", "", t) for t in re.split(r"<br>", text)]
            tw = min(w, max(len(t) for t in lines) * size * (0.58 if bold else 0.52))
            th = size * 1.25 * len(lines)
            tx = x + (w - tw) / 2 if align == "center" else (x + w - tw if align == "right" else x)
            self.texts.append((" ".join(lines), tx, y + (h - th) / 2, tw, th))
        return self.vertex(text, st, x, y, w, h)

    def arrow(self, x1, y1, x2, y2, color, width=5, dashed=False, both=False, points=(), end=True):
        i = self.nid("e")
        st = (f"endArrow={'classic;endFill=1;endSize=7' if end else 'none'};html=1;rounded=0;strokeWidth={width};strokeColor={color};"
              + ("dashed=1;dashPattern=8 6;" if dashed else "") + ("startArrow=classic;startFill=1;startSize=7;" if both else ""))
        chain = [(x1, y1)] + list(points) + [(x2, y2)]
        if end:
            self.segs.extend(zip(chain, chain[1:]))
        pts = "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points)
        arr = f'<Array as="points">{pts}</Array>' if pts else ""
        self.cells.append(f'<mxCell id="{i}" value="" style="{st}" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                          f'<mxPoint x="{x1}" y="{y1}" as="sourcePoint"/><mxPoint x="{x2}" y="{y2}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')

    def link(self, x1, y1, x2, y2, color="#9ca3af", width=2):
        """thin undirected line (topology), not checked against text"""
        self.arrow(x1, y1, x2, y2, color, width, end=False)

    def band(self, x, y, w, h, fill, size=80, opacity=85):
        st = (f"shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;size={size};whiteSpace=wrap;html=1;"
              f"fillColor={fill};strokeColor=none;opacity={opacity};{F}")
        return self.vertex("", st, x, y, w, h)

    def blob(self, x, y, w, h, fill="#bcd3f2", opacity=70):
        return self.vertex("", f"ellipse;whiteSpace=wrap;html=1;fillColor={fill};strokeColor=none;opacity={opacity};{F}", x, y, w, h)

    def step(self, n, x, y):
        st = ("ellipse;whiteSpace=wrap;html=1;aspect=fixed;fontStyle=1;fontSize=18;fontFamily=Helvetica;fillColor=#5fa58f;"
              "strokeColor=#2d5a4d;strokeWidth=2;fontColor=#ffffff;")
        return self.vertex(str(n), st, x, y, 36, 36)

    def bubble(self, text, x, y, w, h, size=18):
        st = (f"shape=callout;perimeter=calloutPerimeter;whiteSpace=wrap;html=1;size=26;position=0.35;base=26;fillColor=#ffffff;"
              f"strokeColor=#374151;strokeWidth=2.5;fontSize={size};fontStyle=1;{F}")
        self.texts.append((text, x + 10, y + h / 2 - size, w - 20, size * 2.5))
        return self.vertex(text, st, x, y, w, h)

    def pill(self, text, x, y, w, h, fill, stroke, color, size=20):
        st = (f"rounded=1;arcSize=40;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};strokeWidth=2.5;fontStyle=1;"
              f"fontSize={size};{F.replace(INK, color)}")
        self.texts.append((text, x + 10, y + h / 2 - size * 0.6, w - 20, size * 1.2))
        return self.vertex(text, st, x, y, w, h)

    def legend(self, x, y, color, text, dashed=False, width=6, size=20):
        self.arrow(x, y, x + 90, y, color, width, dashed=dashed)
        self.label(text, x + 105, y - 15, 520, 30, size=size, align="left", track=False)

    @staticmethod
    def _hit(seg, box, pad):
        (x1, y1), (x2, y2) = seg
        bx, by, bw, bh = box
        bx, by, bw, bh = bx - pad, by - pad, bw + 2 * pad, bh + 2 * pad
        for k in range(301):
            t = k / 300
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            if bx <= x <= bx + bw and by <= y <= by + bh:
                return True
        return False

    def check(self, pad=None):
        pad = int(os.environ.get("PAD", "8")) if pad is None else pad
        clash = [(t[0], s) for t in self.texts for s in self.segs if self._hit(s, t[1:], pad)]
        for name, seg in clash:
            print("ARROW CROSSES TEXT:", name, seg)
        print("arrow-text clashes:", len(clash))
        return len(clash)

    def write(self, path):
        xml = (f'<mxfile host="Electron" type="device"><diagram id="{self.name}" name="{self.name}">'
               f'<mxGraphModel dx="{self.w}" dy="{self.h}" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
               f'fold="1" page="1" pageScale="1" pageWidth="{self.w}" pageHeight="{self.h}" background="#ffffff" math="0" shadow="0">'
               '<root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(self.cells) + "</root></mxGraphModel></diagram></mxfile>")
        with open(path, "w", encoding="utf-8") as f:
            f.write(xml)
        print("wrote", path, len(self.cells), "cells")
