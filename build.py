"""나눠 둔 파일을 dist/index.html 한 파일로 합칩니다. 사용법: python3 build.py"""
import base64
import pathlib

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "css/style.css").read_text(encoding="utf-8")
js = (root / "js/app.js").read_text(encoding="utf-8")
notice = (root / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")

for name in ("palm", "fist"):
    data = base64.b64encode((root / f"assets/{name}.webp").read_bytes()).decode()
    js = js.replace(f"assets/{name}.webp", f"data:image/webp;base64,{data}")

css_tag = '<link rel="stylesheet" href="css/style.css">'
js_tag = '<script src="js/app.js"></script>'
assert css_tag in html and js_tag in html
html = html.replace(css_tag, f"<style>\n{css}</style>")
html = html.replace(js_tag, f"<script>\n/*\n{notice}*/\n{js}</script>")

out = root / "dist"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
print("dist/index.html 완성")
