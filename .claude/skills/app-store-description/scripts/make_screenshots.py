#!/usr/bin/env python3
"""設定ファイルから、ストア提出用のスクリーンショットを作る（Pillowが必要: pip install pillow）。

python3 make_screenshots.py design.json --out 出力先
python3 make_screenshots.py design.json --out 出力先 --only 1,4     # 一部だけ作り直す
端末は必ず下端まで収める。設定ファイルの書き方は examples/design.json と references/design.md。
出力: 01.png… と、全体の確認用 preview.png（下段は検索結果に近い幅120px）。
"""
import argparse
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from design_common import font, load_design, open_image, rounded

SIZES = {(1398, 2034), (2007, 2853), (1320, 2868), (1290, 2796), (1260, 2736), (1284, 2778), (1242, 2688), (2064, 2752), (2048, 2732)}
COLORS = {"background": ["#EAF3FF", "#D6E8FF"], "text": "#0F1B2D", "note": "#4A5A70", "accent": "#007AFF"}


def background(size, colors):
    top, bottom = (colors if isinstance(colors, list) else [colors, colors])
    ramp = Image.linear_gradient("L").resize(size)
    return Image.composite(Image.new("RGB", size, bottom), Image.new("RGB", size, top), ramp)


def luminance(color):
    v = [c / 255 for c in Image.new("RGB", (1, 1), color).getpixel((0, 0))]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(a, b):
    a, b = sorted((luminance(a), luminance(b)))
    return (b + 0.05) / (a + 0.05)


def fit_font(draw, style, weight, size, lines, width):
    """幅に収まる最大の文字（指定より大きくはしない）"""
    f = font(style, weight, size)
    widest = max(draw.textlength(t, font=f) for t in lines)
    return f if widest <= width else font(style, weight, size * width / widest)


def draw_title(draw, line, strong, f, x, y, colors):
    """1行を中央に描く。strongの部分だけ強調色にする"""
    parts = [(line, colors["text"])]
    if strong and strong in line:
        a, b = line.split(strong, 1)
        parts = [(a, colors["text"]), (strong, colors["accent"]), (b, colors["text"])]
    x -= draw.textlength(line, font=f) / 2
    for text, color in parts:
        draw.text((x, y), text, font=f, fill=color, anchor="ls")
        x += draw.textlength(text, font=f)


def device(screen, width, height):
    """画面全体を枠に入れ、指定の範囲に収まる最大の大きさにする"""
    edge = 0.022
    ratio = screen.height / screen.width
    w = min(width, height / (ratio * (1 - 2 * edge) + 2 * edge))
    b = round(w * edge)
    iw, ih = round(w) - 2 * b, round((w - 2 * b) * ratio)
    r = round(w * (0.135 if ratio > 1.9 else 0.045))
    body = rounded(Image.new("RGB", (iw + 2 * b, ih + 2 * b), "#15181D"), r)
    inner = rounded(screen.convert("RGB").resize((iw, ih), Image.LANCZOS), r - b)
    body.alpha_composite(inner, (b, b))
    return body, (b, iw, ih)


def paste_shadow(canvas, im, xy, blur, alpha=70):
    pad = blur * 3
    shadow = Image.new("L", (im.width + 2 * pad, im.height + 2 * pad), 0)
    shadow.paste(im.getchannel("A").point(lambda v: v * alpha // 255), (pad, pad))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste(Image.new("RGB", shadow.size, "#0B1A2E"), (xy[0] - pad, xy[1] - pad + blur // 2), shadow)
    canvas.paste(im, xy, im)


def render(n, shot, design, base, size, warn):
    W, H = size
    style = design.get("font", "gothic")
    colors = {**COLORS, **design.get("colors", {}), **shot.get("colors", {})}
    canvas = background(size, colors["background"])
    draw = ImageDraw.Draw(canvas)
    unit = min(W, H * 0.4603)  # iPadでも文字が大きくなりすぎないよう、縦横比をiPhoneに合わせて測る
    ends = colors["background"] if isinstance(colors["background"], list) else [colors["background"]]
    for key in ("text", "note", "accent"):
        if (key != "accent" or shot.get("strong")) and (low := contrast(colors[key], ends[0])) < (4.5 if key == "note" else 3):
            warn(n, f"{key} の色が背景に対して薄い（明暗の比 {low:.1f}）")

    lines = [t.strip() for t in shot["title"].split("/")]
    if len(lines) > 2:
        warn(n, "見出しが3行以上")
    want = design.get("title_size", 0.10) * unit
    f = fit_font(draw, style, "bold", want, lines, W * 0.90)
    if f.size < unit * 0.085:
        warn(n, f"見出しの文字が画像幅の{f.size / unit:.1%}まで縮んだ。1行を9字前後に短くする")
    if shot.get("strong") and not any(shot["strong"] in t for t in lines):
        warn(n, f"強調する語「{shot['strong']}」が見出しの1行の中にない")
    text = " ".join(str(shot.get(k, "")) for k in ("title", "note", "label", "badge"))
    if re.search(r"[¥￥]|\d+\s*円|無料|Android|Google Play", text):
        warn(n, "価格・無料・他のOSの記載がある（審査指針 2.3.7 / 2.3.10）")

    y = H * 0.045
    if shot.get("label"):
        lf = fit_font(draw, style, "bold", unit * 0.043, [shot["label"]], W * 0.9)
        y += lf.size
        draw.text((W / 2, y), shot["label"], font=lf, fill=colors["accent"], anchor="ms")
        y += unit * 0.045
    y += f.size * 0.95
    for i, t in enumerate(lines):
        draw_title(draw, t, shot.get("strong"), f, W / 2, y + i * f.size * 1.28, colors)
    y += (len(lines) - 1) * f.size * 1.28 + f.size * 0.2
    if shot.get("note"):
        nf = fit_font(draw, style, "medium", unit * 0.045, [shot["note"]], W * 0.9)
        y += unit * 0.035 + nf.size
        draw.text((W / 2, y), shot["note"], font=nf, fill=colors["note"], anchor="ms")
    if shot.get("badge"):
        bf = font(style, "bold", unit * 0.036)
        tw = draw.textlength(shot["badge"], font=bf)
        h = bf.size * 1.9
        y += unit * 0.035
        draw.rounded_rectangle((W / 2 - tw / 2 - h / 2, y, W / 2 + tw / 2 + h / 2, y + h), h / 2, fill=colors["accent"])
        draw.text((W / 2, y + h / 2), shot["badge"], font=bf, fill="white", anchor="mm")
        y += h

    screen = open_image(base / shot["screen"])
    if screen.width < W * 0.6:
        warn(n, f"画面の画像が小さい（幅{screen.width}px）。ぼやけるので撮り直す")
    if screen.height <= screen.width:
        warn(n, "画面の画像が横長。縦向きの全画面で撮る")
    elif H / W > 1.9 and screen.height / screen.width < 2.0:
        warn(n, "画面の縦横比が今のiPhoneと違う。上下を切った画像でないか確かめる")
    # 見出しの行数が違っても、端末の上端は全枚でそろえる
    top = max(y + unit * 0.06, H * design.get("device_top", 0.27))
    body, (b, iw, ih) = device(screen, W * 0.86, H * 0.965 - top)
    left, top = (W - body.width) // 2, round(top)
    paste_shadow(canvas, body, (left, top), round(W * 0.022))

    if zoom := shot.get("zoom"):  # 見せたい部分だけを拡大して重ねる
        x0, y0, x1, y1 = zoom["box"]
        if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
            raise SystemExit(f"{n}枚目: zoom.box は画面に対する割合（0〜1）で [左, 上, 右, 下] の順に書いてください")
        part = screen.convert("RGB").crop((round(x0 * screen.width), round(y0 * screen.height), round(x1 * screen.width), round(y1 * screen.height)))
        w = round(W * zoom.get("width", 0.9))
        part = rounded(part.resize((w, round(part.height * w / part.width)), Image.LANCZOS), W * 0.03)
        cy = top + b + ih * zoom.get("at", (y0 + y1) / 2)
        py = round(min(max(cy - part.height / 2, top), H * 0.965 - part.height))
        paste_shadow(canvas, part, ((W - w) // 2, py), round(W * 0.018), 110)
    return canvas


def preview(images, path):
    big, small, gap = 330, 120, 16
    h = round(big * images[0].height / images[0].width)
    hs = round(small * images[0].height / images[0].width)
    sheet = Image.new("RGB", (gap + len(images) * (big + gap), h + hs + 3 * gap), "white")
    for i, im in enumerate(images):
        sheet.paste(im.resize((big, h), Image.LANCZOS), (gap + i * (big + gap), gap))
        sheet.paste(im.resize((small, hs), Image.LANCZOS), (gap + i * (small + gap // 2), h + 2 * gap))
    sheet.save(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("design")
    p.add_argument("--out", required=True)
    p.add_argument("--only", help="作る枚の番号。例: 1,4")
    a = p.parse_args()
    design, base = load_design(a.design)
    size = tuple(design.get("size", [1320, 2868]))
    shots = design.get("shots") or []
    if not 1 <= len(shots) <= 10:
        raise SystemExit("shots は1〜10枚にしてください")
    for n, s in enumerate(shots, 1):
        if missing := [k for k in ("title", "screen") if not s.get(k)]:
            raise SystemExit(f"{n}枚目: {'、'.join(missing)} がありません")
    only = {int(x) for x in a.only.split(",")} if a.only else set(range(1, len(shots) + 1))
    if bad := only - set(range(1, len(shots) + 1)):
        raise SystemExit(f"--only の番号がありません: {sorted(bad)}")
    warnings = []
    if size not in SIZES:
        warnings.append(f"寸法 {size[0]}×{size[1]} はApp Storeの縦向きの既定にない")
    if len(shots) < 5:
        warnings.append(f"{len(shots)}枚しかない。5枚以上、できれば7枚にする")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    images = []
    for n, s in enumerate(shots, 1):
        path = out / f"{n:02}.png"
        if n in only:
            im = render(n, s, design, base, size, lambda k, m: warnings.append(f"{k}枚目: {m}"))
            im.save(path)
            print(f"保存: {path}")
        elif path.exists():
            im = open_image(path).convert("RGB")
        else:
            continue
        images.append(im)
    preview(images, out / "preview.png")
    print(f"保存: {out / 'preview.png'}（{size[0]}×{size[1]}、{len(images)}枚）")
    for w in warnings:
        print(f"警告: {w}")
    print(f"警告{len(warnings)}件")


if __name__ == "__main__":
    main()
