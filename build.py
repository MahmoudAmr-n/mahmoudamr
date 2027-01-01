"""Rebuild index.html (single file, assets embedded) from template.html.

Assets are stored as base64 text (assets/*.webp.b64) so the whole site
stays plain UTF-8 in git. Run: python3 build.py
"""
import base64
import pathlib

root = pathlib.Path(__file__).resolve().parent
html = (root / "template.html").read_text(encoding="utf-8")


def uri_b64(name: str, mime: str) -> str:
    data = (root / "assets" / name).read_text(encoding="utf-8")
    return f"data:{mime};base64," + "".join(data.split())


def uri_file(name: str, mime: str) -> str:
    raw = (root / "assets" / name).read_bytes()
    return f"data:{mime};base64," + base64.b64encode(raw).decode()


for placeholder, name in [
    ("%%PORTRAIT%%", "portrait.webp.b64"),
    ("%%ROBOT%%", "portrait-robot.webp.b64"),
    ("%%EYEL%%", "eye-left.webp.b64"),
    ("%%EYER%%", "eye-right.webp.b64"),
    ("%%CHROMEA%%", "chrome-a.webp.b64"),
]:
    html = html.replace(placeholder, uri_b64(name, "image/webp"))

html = html.replace("%%OWL%%", uri_file("ofi-owl.svg", "image/svg+xml"))
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html", len(html) // 1024, "KB")
