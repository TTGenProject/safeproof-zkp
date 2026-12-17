"""Export content/media/architecture.{svg,png} from the drawio source: white background, light colours only (no dark-mode inversion)."""
import re, subprocess, os
D = os.path.join(os.environ["LOCALAPPDATA"], "Programs", "draw.io", "draw.io.exe")
src = "content/media/architecture.drawio"
subprocess.run([D, "--export", "--format", "svg", "--output", "content/media/architecture.svg", src], check=True)
subprocess.run([D, "--export", "--format", "png", "-s", "1.9", "--output", "content/media/architecture.png", src], check=True)
p = "content/media/architecture.svg"
s = open(p, encoding="utf8").read()
s = re.sub(r'light-dark\(\s*([^,()]+(?:\([^()]*\))?[^,()]*)\s*,\s*[^()]*(?:\([^()]*\))?[^()]*\)', r'\1', s)
s = s.replace("color-scheme: light dark;", "color-scheme: light;")
open(p, "w", encoding="utf8").write(s)
print("light-dark left:", len(re.findall("light-dark", s)))
