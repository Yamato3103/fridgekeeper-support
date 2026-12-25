"""画像を作るスクリプトの共通部品（Pillowが必要: pip install pillow）。"""
import http.client
import io
import json
import re
import tarfile
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from fetch_listings import API, UA, get, get_json

CACHE = Path.home() / ".cache" / "app-store-description"
# どの環境でも同じ見た目になるよう、配布自由な書体（SIL OFL）の版を固定して使う
FONTS = {
    "gothic": ("noto-sans-jp", "0.4.4", {"bold": "800ExtraBold/NotoSansJP_800ExtraBold.ttf", "medium": "500Medium/NotoSansJP_500Medium.ttf"}),
    "rounded": ("m-plus-rounded-1c", "0.4.4", {"bold": "800ExtraBold/MPLUSRounded1c_800ExtraBold.ttf", "medium": "500Medium/MPLUSRounded1c_500Medium.ttf"}),
}


def font_path(style, weight):
    """書体名（gothic / rounded）かフォントファイルのパスから、使うファイルを返す"""
    if style not in FONTS:
        path = Path(style).expanduser()
        if not path.is_file():
            raise SystemExit(f"書体が見つかりません: {style}（gothic / rounded / フォントファイルのパス）")
        return path
    package, version, files = FONTS[style]
    path = CACHE / f"{package}-{version}-{weight}.ttf"
    if not path.exists():
        url = f"https://registry.npmjs.org/@expo-google-fonts/{package}/-/{package}-{version}.tgz"
        print(f"書体を取得しています（初回だけ）: {package}")
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                archive = tarfile.open(fileobj=io.BytesIO(r.read()))
        except OSError as e:
            for f in Path("/System/Library/Fonts").glob("*.ttc"):  # Macで通信できないとき
                if unicodedata.normalize("NFC", f.name) == ("ヒラギノ角ゴシック W7.ttc" if weight == "bold" else "ヒラギノ角ゴシック W4.ttc"):
                    print(f"取得できないため {f.name} を使います")
                    return f
            raise SystemExit(f"書体を取得できません（{e}）。font にフォントファイルのパスを指定してください")
        CACHE.mkdir(parents=True, exist_ok=True)
        for w, name in files.items():
            (CACHE / f"{package}-{version}-{w}.ttf").write_bytes(archive.extractfile(f"package/{name}").read())
    return path


def font(style, weight, size):
    return ImageFont.truetype(str(font_path(style, weight)), round(size))


def rounded(im, radius, scale=4):
    """角を丸めた透過画像にする"""
    mask = Image.new("L", (im.width * scale, im.height * scale), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), radius * scale, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask.resize(im.size, Image.LANCZOS))
    return out


def clip(draw, text, fnt, width):
    """幅に収まらない文字を … で省く"""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "…", font=fnt) > width:
        text = text[:-1]
    return text + "…"


def open_image(path):
    try:
        im = Image.open(path)
        im.load()
        return im
    except OSError as e:
        raise SystemExit(f"画像を開けません: {path}（{e}）")


def download(url, size):
    # 末尾の「512x512bb.jpg」を差し替えると任意の大きさで取得できる
    req = urllib.request.Request(url.rsplit("/", 1)[0] + f"/{size}bb.jpg", headers={"User-Agent": UA})
    for attempt in range(3):  # 途中で切れることがあるので取り直す
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return Image.open(io.BytesIO(r.read())).convert("RGB")
        except (OSError, http.client.HTTPException) as e:
            error = e
    print(f"画像の取得失敗: {error}")
    return None


def search_apps(term, limit, country="jp", skip=None):
    """検索結果の順にアプリ情報を返す。skipは自分のアプリID"""
    page = get(f"https://apps.apple.com/{country}/iphone/search?term={urllib.parse.quote(term)}")
    ids = [i for i in dict.fromkeys(re.findall(r'href="[^"]*/app/[^"]*id(\d+)', page)) if i != str(skip)][:limit]
    if not ids:
        raise SystemExit(f"「{term}」の検索結果を取得できませんでした")
    info = {str(x["trackId"]): x for x in get_json(f"{API}/lookup?id={','.join(ids)}&country={country}")["results"]}
    return [info[i] for i in ids if i in info]


def load_design(path):
    path = Path(path)
    try:
        return json.loads(path.read_text(encoding="utf-8")), path.parent
    except FileNotFoundError:
        raise SystemExit(f"設定ファイルがありません: {path}")
    except json.JSONDecodeError as e:
        raise SystemExit(f"設定ファイルの書き方に誤りがあります: {path} {e}")
