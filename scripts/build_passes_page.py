#!/usr/bin/env python3
"""JRのパスのページ（passes/index.html）を作る。

使い方（リポジトリのいちばん上で）:
    python3 scripts/build_passes_page.py

- パスの料金・日数・乗れる範囲・使い方の例・ふつうの運賃は scripts/passes_data.py の中（直すのはそちら）
- マップのカードの写真と名前は、トップページ（index.html）のカードから自動で取る
  （トップのカードの写真を変えたら、もう一度実行する。小さい写真は thumbs/passes/ に作る）
- ネットの写真（Wikimedia Commons）を使ったカードは、ページの下にクレジットを自動で出す
- 調べたときの元の記録（各社のページの内容・運賃の検索結果）は _tools/passes_research/ （公開しない）
"""
import html
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_tools"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import guide_tiles as gt  # noqa: E402  写真のクレジットの読み取りを共通で使う
import passes_data as D   # noqa: E402

OUT = os.path.join(ROOT, "passes", "index.html")
THUMB_DIR = "thumbs/passes"
LONG = 640


def a(s):
    return html.escape(s, quote=True)


def yen(n):
    return f"¥{n:,}"


def tx(d, tag="span", cls="", extra=""):
    """{ja, en} を data-ja / data-en つきの要素にする（最初は日本語。passes.js が切り替える）"""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-ja="{a(d["ja"])}" data-en="{a(d["en"])}">{d["ja"]}</{tag}>'


# ---------- トップページのカード（写真・名前）を読む ----------
def read_cards():
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    cards = {}
    for m in re.finditer(r'<a class="card" href="([^"]+)">\s*<figure><img src="([^"]+)".*?<h3 data-ja="([^"]*)" data-en="([^"]*)"', s, re.S):
        href, img, hj, he = m.group(1), m.group(2), html.unescape(m.group(3)), html.unescape(m.group(4))
        cards.setdefault(href, {"img": img, "ja": hj, "en": he})
    return cards


def small(img):
    """カードの写真の小さい版を thumbs/passes/ に作る（macOS の sips。元の写真は位置情報を消してある）"""
    src = os.path.join(ROOT, img)
    name = img.replace("images/", "").replace("thumbs/", "").replace("/img/", "-").replace("/", "-")
    rel = f"{THUMB_DIR}/{os.path.splitext(name)[0]}.jpg"
    dst = os.path.join(ROOT, rel)
    if not (os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        subprocess.run(["sips", "-Z", str(LONG), "-s", "format", "jpeg", "-s", "formatOptions", "76", src, "--out", dst],
                       check=True, capture_output=True)
    w, h = gt.img_size(dst)
    return rel, w, h


def credit_lookup():
    out = dict(gt.route_credits())
    for gid in gt.GUIDES:
        G = gt.load_guide(gid)
        if not G:
            continue
        for k, v in gt.guide_credits(gid, G).items():
            out[k] = v
            gid_, _, f = k.partition("/img/")
            out[f"thumbs/{gid_}/{os.path.splitext(f)[0]}.jpg"] = v   # トップのタイルの写真
    return out


# ---------- ページの部品 ----------
def map_tiles(hrefs, cards, used):
    out = ['<ul class="maps">']
    for h in hrefs:
        c = cards.get(h)
        if not c:
            sys.exit(f"トップページにカードがありません: {h}")
        rel, w, hgt = small(c["img"])
        used.append((c["img"], c))
        note = D.MAP_NOTES.get(h)
        out.append(f'<li><a href="../{a(h)}"><img src="../{rel}" alt="" width="{w}" height="{hgt}" loading="lazy" decoding="async">'
                   f'{tx({"ja": c["ja"], "en": c["en"]}, "b")}{tx(note, "small") if note else ""}</a></li>')
    out.append("</ul>")
    return "\n".join(out)


def plan_html(p):
    rows, total = [], 0
    for d in p["days"]:
        cost = sum(D.FARES[k]["yen"] * n for k, n in d["fares"])
        total += cost
        link = f' <a class="to" href="../{a(d["map"])}">{tx({"ja": "マップ →", "en": "Map →"})}</a>' if d.get("map") else ""
        rows.append(f'<li>{tx(d["label"], "b")}<span class="what">{tx(d["text"])}{link}</span>'
                    f'<span class="y">{yen(cost) if cost else "—"}</span></li>')
    price, save = p["price"], total - p["price"]
    lab = p.get("price_label") or {"ja": "パスなら", "en": "With the pass"}
    box = (f'<div class="save"><p>{tx({"ja": "きっぷを1回ずつ買うと", "en": "Buying each ticket"})}<b>{yen(total)}</b></p>'
           f'<p>{tx(lab)}<b>{yen(price)}</b></p>'
           f'<p class="diff">{tx({"ja": f"{yen(save)} 安くなります", "en": f"You save {yen(save)}"})}</p></div>')
    note = tx(p["note"], "p", "fine") if p.get("note") else ""
    return f'<div class="plan">{tx(p["title"], "h4")}<ol class="days">' + "".join(rows) + f"</ol>{box}{note}</div>"


def src_html(items, ja_pre, en_pre):
    links = " ".join(f'<a href="{a(u)}" target="_blank" rel="noopener">{a(t)}</a>' for t, u in items)
    return f'<p class="src">{tx({"ja": ja_pre, "en": en_pre})} {links}</p>'


def pass_html(P, cards, used):
    prices = "".join(
        f'<span class="pr">{tx({"ja": f"{d}日間", "en": f"{d} days" if d > 1 else "1 day"}, "i")}<b>{yen(v)}</b></span>'
        for d, v in P["prices"])
    parts = [f'<section class="pass" id="{P["id"]}">',
             tx(P["who"], "p", "who"),
             f'<h3>{tx(P["name"])}</h3>',
             tx(P["name_alt"], "p", "alt"),
             f'<p class="prices">{prices}</p>']
    if P.get("price_note"):
        parts.append(tx(P["price_note"], "p", "price-note"))
    parts.append(tx(P["best"], "p", "best"))
    if P.get("maps"):
        parts.append(tx({"ja": "このパスで行けるマップ", "en": "Maps this pass gets you to"}, "h4"))
        parts.append(map_tiles(P["maps"], cards, used))
    for p in P.get("plans", []):
        parts.append(plan_html(p))
    if P.get("points"):
        parts.append(tx({"ja": "知っておくこと", "en": "Good to know"}, "h4"))
        parts.append('<ul class="pts">' + "".join(f"<li>{tx(x)}</li>" for x in P["points"]) + "</ul>")
    parts.append(src_html(P["sources"], f"料金・乗れる範囲の出典（{D.CHECKED_JA}に確認）：", f"Prices and coverage (checked {D.CHECKED_EN}):"))
    parts.append("</section>")
    return "\n".join(parts)


CSS = """
  :root {
    --paper: #F2F0EA; --card: #FFFFFF; --ink: #1B1F1D; --muted: #535D57; --rule: #DAD6CD;
    --route: #AE3A22; --guide: #24406B; --gold: #B8913A;
    --shadow: 0 1px 2px rgba(27,31,29,.06), 0 6px 18px rgba(27,31,29,.08);
    --f: 'Zen Kaku Gothic New', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', system-ui, sans-serif;
    --f-display: 'Marcellus', 'Optima', 'Palatino', serif;
    color-scheme: light;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --paper: #131518; --card: #1B1E22; --ink: #ECE9E2; --muted: #A7ADB4; --rule: #2E3238;
      --route: #E2896F; --guide: #8FB0DD; --gold: #D9B562;
      --shadow: 0 1px 2px rgba(0,0,0,.3), 0 8px 24px rgba(0,0,0,.28);
      color-scheme: dark;
    }
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; }
  html { scroll-padding-top: calc(64px + env(safe-area-inset-top, 0px)); }
  body { background: var(--paper); color: var(--ink); font-family: var(--f); font-size: 16px; line-height: 1.75; -webkit-text-size-adjust: 100%; }
  a { color: inherit; }
  :focus-visible { outline: 2px solid var(--gold); outline-offset: 2px; }
  .wrap { max-width: 1040px; margin: 0 auto; padding: 0 max(16px, env(safe-area-inset-left, 0px)) 0 max(16px, env(safe-area-inset-right, 0px)); }
  .bar { position: sticky; top: 0; z-index: 10; background: color-mix(in srgb, var(--paper) 92%, transparent); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); border-bottom: 1px solid var(--rule); padding-top: env(safe-area-inset-top, 0px); }
  .bar .wrap { display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 56px; }
  .brand { display: flex; align-items: baseline; gap: 8px; text-decoration: none; white-space: nowrap; }
  .brand b { font-size: 16px; letter-spacing: .04em; }
  .brand span { font-family: var(--f-display); font-size: 13px; letter-spacing: .22em; color: var(--muted); }
  .lang { display: flex; border: 1px solid var(--ink); background: var(--card); flex: none; }
  .lang button { font: 500 13px/1 var(--f); padding: 10px 13px; border: 0; background: transparent; color: var(--ink); cursor: pointer; min-height: 38px; }
  .lang button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }
  .back { display: inline-block; margin: 16px 0 0; font-size: 14px; color: var(--muted); text-decoration: none; }
  .hero { padding: 14px 0 4px; }
  .eyebrow { font-family: var(--f-display); font-size: 13px; letter-spacing: .24em; text-transform: uppercase; color: var(--gold); margin: 0 0 6px; }
  .hero h1 { font-size: clamp(26px, 6.4vw, 40px); line-height: 1.35; letter-spacing: .04em; margin: 0 0 14px; }
  .hero .lead { color: var(--muted); margin: 0; max-width: 42em; }

  .pick { margin: 24px 0 0; padding: 14px; background: var(--card); border: 1px solid var(--rule); box-shadow: var(--shadow); }
  .pick h2 { margin: 0 0 10px; font-size: 15px; }
  .pick nav { display: flex; flex-wrap: wrap; gap: 8px; }
  .pick a { display: inline-flex; align-items: center; min-height: 40px; padding: 6px 12px; font-size: 14px; font-weight: 500; line-height: 1.3; text-decoration: none; background: var(--paper); border: 1px solid var(--ink); }
  .pick a:hover { background: var(--ink); color: var(--paper); }

  .group { padding: 34px 0 0; }
  .group-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; border-top: 1px solid var(--ink); padding-top: 12px; margin-bottom: 4px; }
  .group-head h2 { font-size: 20px; letter-spacing: .03em; margin: 0; }
  .group-head .en { font-family: var(--f-display); font-size: 13px; letter-spacing: .2em; text-transform: uppercase; color: var(--guide); }
  .group-note { color: var(--muted); font-size: 14px; margin: 0 0 4px; }

  .pass { margin: 16px 0 0; padding: 16px; background: var(--card); border: 1px solid var(--rule); border-top: 3px solid var(--guide); box-shadow: var(--shadow); }
  .pass .who { margin: 0; font-size: 12.5px; font-weight: 700; letter-spacing: .06em; color: var(--guide); }
  .pass h3 { margin: 2px 0 0; font-size: 21px; line-height: 1.4; letter-spacing: .02em; }
  .pass .alt { margin: 0; font-family: var(--f-display); font-size: 14px; letter-spacing: .04em; color: var(--muted); line-height: 1.5; }
  .prices { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0 0; }
  .pr { display: inline-flex; align-items: baseline; gap: 6px; padding: 5px 10px; border: 1.5px solid var(--ink); background: var(--paper); }
  .pr i { font-style: normal; font-size: 13px; }
  .pr b { font-size: 18px; font-variant-numeric: tabular-nums; }
  .price-note { margin: 6px 0 0; font-size: 13px; color: var(--muted); }
  .best { margin: 10px 0 0; font-size: 15.5px; }
  .pass h4 { margin: 20px 0 8px; font-size: 14.5px; letter-spacing: .03em; border-left: 3px solid var(--gold); padding-left: 8px; line-height: 1.5; }

  .maps { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
  @media (min-width: 640px) { .maps { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
  @media (min-width: 900px) { .maps { grid-template-columns: repeat(5, minmax(0, 1fr)); } }
  .maps a { display: flex; flex-direction: column; height: 100%; text-decoration: none; background: var(--paper); border: 1px solid var(--rule); }
  .maps img { display: block; width: 100%; height: auto; aspect-ratio: 3 / 2; object-fit: cover; background: var(--rule); }
  .maps b { display: block; padding: 6px 8px 0; font-size: 13.5px; line-height: 1.4; }
  .maps small { display: block; padding: 3px 8px 8px; font-size: 12px; line-height: 1.45; color: var(--muted); }
  .maps b:last-child { padding-bottom: 8px; }
  .maps a:hover b { text-decoration: underline; }

  .plan { margin: 4px 0 0; }
  .days { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }
  .days li { display: grid; grid-template-columns: 3.6em minmax(0, 1fr) auto; gap: 2px 10px; align-items: baseline; padding: 9px 0; border-bottom: 1px solid var(--rule); font-size: 14.5px; line-height: 1.55; }
  .days li > b { font-size: 12.5px; color: var(--muted); white-space: nowrap; }
  .days .y { font-variant-numeric: tabular-nums; white-space: nowrap; font-weight: 500; }
  .days .to { font-size: 13px; font-weight: 700; color: var(--route); text-decoration: none; white-space: nowrap; }
  .save { display: grid; grid-template-columns: 1fr 1fr; margin: 12px 0 0; border: 1.5px solid var(--ink); }
  .save p { margin: 0; padding: 8px 10px; font-size: 13px; line-height: 1.4; display: flex; flex-direction: column; gap: 2px; }
  .save p b { font-size: 19px; font-variant-numeric: tabular-nums; }
  .save p + p { border-left: 1px solid var(--rule); }
  .save .diff { grid-column: 1 / -1; display: block; text-align: center; border-left: 0 !important; background: var(--ink); color: var(--paper); font-size: 17px; font-weight: 700; padding: 9px 10px; }
  .fine { margin: 6px 0 0; font-size: 12.5px; color: var(--muted); }
  .pts { margin: 0; padding-left: 1.2em; font-size: 14.5px; }
  .pts li { margin: 5px 0; }
  .src { margin: 14px 0 0; font-size: 12px; line-height: 1.6; color: var(--muted); overflow-wrap: anywhere; }
  .src a { color: var(--muted); }

  .tips { margin: 40px 0 0; padding: 16px; background: color-mix(in srgb, var(--gold) 10%, var(--card)); border: 1px solid var(--rule); }
  .tips h2 { margin: 0 0 8px; font-size: 18px; }
  .tips ul { margin: 0; padding-left: 1.2em; font-size: 14.5px; }
  .tips li { margin: 6px 0; }
  .credits { margin: 10px 0 0; font-size: 12px; }
  .credits summary { cursor: pointer; padding: 6px 0; }
  .credits p { margin: 4px 0; }
  .credits ul { margin: 4px 0 0; padding-left: 1.2em; line-height: 1.6; }
  .credits a { color: var(--muted); }
  .foot { margin: 40px 0 0; padding: 22px 0 calc(48px + env(safe-area-inset-bottom, 0px)); border-top: 1px solid var(--rule); font-size: 13px; color: var(--muted); }
  .foot p { margin: 0 0 6px; }
"""

TEMPLATE = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://cloudflareinsights.com; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{{title_ja}}</title>
<meta name="title-ja" content="{{title_ja}}">
<meta name="title-en" content="{{title_en}}">
<meta name="description" content="{{desc}}">
<meta name="theme-color" content="#F2F0EA">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap">
<style>{{css}}</style>
<meta name="robots" content="noimageindex">
<script src="../assets/protect.js?v=1" defer></script>
<!-- アクセス解析（Cloudflare Web Analytics）。scripts/add_analytics.py で出し入れする -->
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "a03a76ba7f7a405383dd6b9b15210e77"}'></script>
</head>
<body>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../"><b>Toshi's</b><span>MAPS</span></a>
    <div class="lang" role="group" aria-label="Language / 言語">
      <button type="button" data-lang="en" lang="en">EN</button>
      <button type="button" data-lang="ja" lang="ja">日本語</button>
    </div>
  </div>
</header>
<main class="wrap">
  <a class="back" href="../" data-ja="← マップ一覧" data-en="← All maps">← マップ一覧</a>
  <section class="hero">
    <p class="eyebrow">Rail Passes</p>
    {{h1}}
    {{lead}}
  </section>
  <div class="pick">
    {{pick_h}}
    <nav aria-label="行き先 / Destinations">{{pick}}</nav>
  </div>
{{body}}
  <section class="tips" id="tips">
    {{tips_h}}
    <ul>{{tips}}</ul>
    {{tips_src}}
  </section>
  <footer class="foot">
    {{foot}}
    <p><a href="../" data-ja="← マップ一覧へ" data-en="← Back to all maps">← マップ一覧へ</a></p>
    {{credits}}
  </footer>
</main>
<script src="../assets/passes.js?v=1"></script>
</body>
</html>
"""


def build():
    cards = read_cards()
    used, body = [], []
    for G in D.GROUPS:
        body.append(f'  <section class="group" id="{G["id"]}">')
        body.append(f'<div class="group-head">{tx(G["title"], "h2")}<span class="en">{a(G["en_small"])}</span></div>')
        if G.get("note"):
            body.append(tx(G["note"], "p", "group-note"))
        for pid in G["passes"]:
            body.append(pass_html(D.PASSES[pid], cards, used))
        body.append("  </section>")

    cl = credit_lookup()
    items, seen = [], set()
    for img, c in used:
        hit = cl.get(img)
        if hit and img not in seen:
            seen.add(img)
            items.append(gt.credit_li(c["ja"], c["en"], hit[1], hit[0], "        "))
    credits = ""
    if items:
        credits = ("<details class=\"credits\">"
                   + tx({"ja": "このページの写真のクレジット", "en": "Photo credits for this page"}, "summary")
                   + tx({"ja": "次の写真は Wikimedia Commons から、ライセンスに従って縮小して使っています。",
                         "en": "These photos are from Wikimedia Commons, resized, used under their licenses."}, "p")
                   + "<ul>\n" + "\n".join(items) + "\n      </ul></details>")

    rep = {
        "css": CSS, "title_ja": a(D.TITLE["ja"]), "title_en": a(D.TITLE["en"]), "desc": a(D.DESC),
        "h1": tx(D.H1, "h1"), "lead": tx(D.LEAD, "p", "lead"),
        "pick_h": tx({"ja": "行きたい場所から選ぶ", "en": "Pick by where you want to go"}, "h2"),
        "pick": "".join(f'<a href="#{a(t)}">{tx(lbl)}</a>' for lbl, t in D.PICKER),
        "body": "\n".join(body),
        "tips_h": tx({"ja": "どのパスにも共通のこと", "en": "True for every pass"}, "h2"),
        "tips": "".join(f"<li>{tx(x)}</li>" for x in D.TIPS),
        "tips_src": src_html(D.TIPS_SRC, f"出典（{D.CHECKED_JA}に確認）：", f"Source (checked {D.CHECKED_EN}):"),
        "foot": tx(D.FOOT, "p"), "credits": credits,
    }
    page = TEMPLATE
    for k, v in rep.items():
        page = page.replace("{{" + k + "}}", v)
    ids = set(re.findall(r'id="([^"]+)"', page))
    for _, t in D.PICKER:
        if t not in ids:
            sys.exit(f"飛び先がありません: #{t}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("passes/index.html を作りました。マップのカード", len(used), "枚（写真", len(set(i for i, _ in used)), "種類）、クレジット", len(items), "件")


if __name__ == "__main__":
    build()
