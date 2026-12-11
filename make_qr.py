"""ジャンル別QRコードを作り直すスクリプト
使い方:  pip install qrcode[pil]
         python make_qr.py https://あなたの公開URL/
→ qr/ フォルダに 8ジャンル分の PNG と SVG ができます。
"""
import sys, os, qrcode

GENRES = [("spot", "観光スポット"), ("washoku", "和食・うどん"), ("western", "洋食・イタリアン"),
          ("ethnic", "エスニック"), ("night", "居酒屋・バー"), ("cafe", "カフェ・喫茶"),
          ("sweets", "スイーツ・パン"), ("gift", "和菓子・お土産")]

base = sys.argv[1] if len(sys.argv) > 1 else "https://claude.ai/artifact/5LhVsZd9sHeEhMreZQCQjX"
base = base.split("#")[0]
os.makedirs("qr", exist_ok=True)
for gid, label in GENRES:
    url = f"{base}#{gid}"
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=4)
    q.add_data(url); q.make(fit=True)
    q.make_image(fill_color="#2a2233", back_color="white").save(f"qr/qr_{gid}.png")
    m = q.get_matrix(); n = len(m)
    rects = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(m) for x, v in enumerate(r) if v)
    with open(f"qr/qr_{gid}.svg", "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges">'
                f'<rect width="{n}" height="{n}" fill="#fff"/><g fill="#2a2233">{rects}</g></svg>')
    print(label, url)
