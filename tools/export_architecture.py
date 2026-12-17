"""Export content/media/architecture.{svg,png} from the drawio source: white background, light colours only (no dark-mode inversion)."""
import re, subprocess, os, base64, urllib.parse, urllib.request
D = os.path.join(os.environ["LOCALAPPDATA"], "Programs", "draw.io", "draw.io.exe")
src = "content/media/architecture.drawio"
subprocess.run([D, "--export", "--format", "svg", "--output", "content/media/architecture.svg", src], check=True)
subprocess.run([D, "--export", "--format", "png", "-s", "1.9", "--output", "content/media/architecture.png", src], check=True)
p = "content/media/architecture.svg"
s = open(p, encoding="utf8").read()
s = re.sub(r'light-dark\(\s*([^,()]+(?:\([^()]*\))?[^,()]*)\s*,\s*[^()]*(?:\([^()]*\))?[^()]*\)', r'\1', s)
s = s.replace("color-scheme: light dark;", "color-scheme: light;")


def embed(m):
    """icons that draw.io links as file:///... only exist on this computer (inside its app.asar): inline them so the deployed page shows them"""
    rel = urllib.parse.unquote(m.group(2)).split("/webapp/", 1)[1]
    url = "https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/" + rel
    data = urllib.request.urlopen(url, timeout=30).read()
    mime = {".svg": "image/svg+xml", ".png": "image/png"}[os.path.splitext(rel)[1].lower()]
    return m.group(1) + "data:" + mime + ";base64," + base64.b64encode(data).decode() + '"'


s, n = re.subn(r'((?:xlink:)?href=")(file:///[^"]+)"', embed, s)
open(p, "w", encoding="utf8").write(s)
print("embedded local icons:", n, "| light-dark left:", len(re.findall("light-dark", s)), "| file:// left:", s.count("file:///"))
