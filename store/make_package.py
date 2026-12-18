"""Lay out the Microsoft Store (MSIX) package folder for Xolve Budget.

usage: python store/make_package.py <app.exe> <out-dir> <version x.y.z> <identity name> <publisher CN=...> <publisher display name>

Writes <out-dir>/AppxManifest.xml, <out-dir>/xolve-budget.exe and <out-dir>/Assets/*.png (tiles, Start menu and
taskbar icons, all from icon-source.png). Pack the folder with the Windows SDK: makeappx pack /d <out-dir> /p app.msix
"""
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image

here = Path(__file__).resolve().parent
exe, out, version, name, publisher, publisher_name = sys.argv[1:7]
out = Path(out)
if out.exists():
    shutil.rmtree(out)
(out / "Assets").mkdir(parents=True)

parts = (version.split(".") + ["0", "0", "0"])[:3]
manifest = (here / "AppxManifest.template.xml").read_text(encoding="utf-8")
for key, value in {"NAME": name, "PUBLISHER": publisher, "PUBLISHER_NAME": publisher_name, "VERSION": ".".join(parts) + ".0"}.items():
    manifest = manifest.replace("{{" + key + "}}", escape(value, {'"': "&quot;"}))
assert "{{" not in manifest
(out / "AppxManifest.xml").write_text(manifest, encoding="utf-8")
shutil.copy(exe, out / "xolve-budget.exe")

INK = (10, 10, 10, 255)
src = Image.open(here.parent / "icon-source.png").convert("RGBA")


def square(size, file, pad=0.0):
    """The Xolve icon tile, optionally on a larger black square with padding (for Start menu tiles)."""
    canvas = Image.new("RGBA", (size, size), INK)
    inner = round(size * (1 - 2 * pad))
    icon = src.resize((inner, inner), Image.LANCZOS)
    canvas.alpha_composite(icon, ((size - inner) // 2, (size - inner) // 2))
    canvas.save(out / "Assets" / file)


square(50, "StoreLogo.png")
square(44, "Square44x44Logo.png")
square(71, "Square71x71Logo.png", 0.12)
square(150, "Square150x150Logo.png", 0.18)
square(310, "Square310x310Logo.png", 0.2)
# taskbar and Start list icons at exact sizes, so Windows doesn't put them on a coloured plate
for s in (16, 24, 32, 44, 48, 256):
    square(s, f"Square44x44Logo.targetsize-{s}_altform-unplated.png")
    square(s, f"Square44x44Logo.targetsize-{s}.png")
wide = Image.new("RGBA", (310, 150), INK)
icon = src.resize((96, 96), Image.LANCZOS)
wide.alpha_composite(icon, ((310 - 96) // 2, 14))
wide.save(out / "Assets" / "Wide310x150Logo.png")
print("package folder ready:", out, "version", ".".join(parts) + ".0")
