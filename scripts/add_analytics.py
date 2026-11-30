#!/usr/bin/env python3
"""Cloudflare Web Analytics の計測タグを、サイトの全ページに入れる（／外す）。

使い方:
    python3 scripts/add_analytics.py <トークン>   タグを入れる・トークンを入れ替える
    python3 scripts/add_analytics.py --remove     タグを外し、CSP を元に戻す

やること（1ページあたり）:
  1. </head> の直前に beacon の <script> を1行入れる
  2. CSP の script-src に https://static.cloudflareinsights.com を足す
     （script-src が無いページには default-src を元に script-src を作る）
  3. CSP の connect-src に https://cloudflareinsights.com を足す
     （connect-src が無いページには connect-src 'self' … を作る）

・リダイレクトだけのページ（kanazawa-daytrips/）は対象外
・scripts/build_passes_page.py はページを丸ごと作り直すので、その中のひな形も同じように直す
・何度実行しても結果は同じ（すでに入っていれば入れ直さない）。トークンを渡し直せば入れ替わる
・--remove で外したとき、もともと script-src / connect-src が無かったページには
  「script-src 'self'」「connect-src 'self'」が残る。default-src 'self' と同じ意味なので
  ふるまいは元のままだが、完全に同じ字面には戻らない
"""
import os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS_HOST = 'https://static.cloudflareinsights.com'
API_HOST = 'https://cloudflareinsights.com'
SKIP = {'kanazawa-daytrips/index.html'}          # 他のページへ送るだけのページ
COMMENT = '<!-- アクセス解析（Cloudflare Web Analytics）。scripts/add_analytics.py で出し入れする -->'
# 古いタグを探す形。Cloudflare が配る素のコード（コメントつき・defer 形式）も拾えるようにしておく
BEACON_RE = re.compile(
    r'[ \t]*(?:<!--[^\n]*?Cloudflare Web Analytics[^\n]*?-->[ \t]*\n?)?'
    r'[ \t]*<script [^\n]*?static\.cloudflareinsights\.com[^\n]*?</script>'
    r'[ \t]*(?:<!--[^\n]*?End Cloudflare Web Analytics[^\n]*?-->)?[ \t]*\n?')


def beacon(token):
    return (COMMENT + '\n<script type="module" src="%s/beacon.min.js" '
            'data-cf-beacon=\'{"token": "%s"}\'></script>\n' % (JS_HOST, token))


def fix_csp(csp):
    """CSP の中身（content="..." の中）に、beacon が必要とする2つの行き先を足す。"""
    parts = [p.strip() for p in csp.split(';') if p.strip()]
    names = [p.split()[0] for p in parts]
    default = next((p for p in parts if p.split()[0] == 'default-src'), "default-src 'self'")

    for name, host in (('script-src', JS_HOST), ('connect-src', API_HOST)):
        if name in names:
            i = names.index(name)
            if host not in parts[i].split():
                parts[i] += ' ' + host
        else:
            # その指示が無いページでは default-src が効いている。それを写して作る
            base = default.split()[1:] or ["'self'"]
            parts.insert(len(parts) - 2 if len(parts) >= 2 else len(parts),
                         name + ' ' + ' '.join(base) + ' ' + host)
    return '; '.join(parts)


def strip_csp(csp):
    parts = [p.strip() for p in csp.split(';') if p.strip()]
    out = []
    for p in parts:
        words = [w for w in p.split() if w not in (JS_HOST, API_HOST)]
        if len(words) > 1:
            out.append(' '.join(words))
    return '; '.join(out)


def edit(path, token):
    rel = os.path.relpath(path, R)
    with open(path, encoding='utf-8') as f:
        s = f.read()
    before = s

    s = BEACON_RE.sub('', s)                                  # 古いタグを外す（トークンの入れ替え用）

    def csp_sub(m):
        inner = strip_csp(m.group(1))
        return m.group(0).replace(m.group(1), inner if token is None else fix_csp(inner))

    s = re.sub(r'(?<=Content-Security-Policy" content=")([^"]*)(?=")', lambda m: csp_sub(m), s)

    if token is not None:
        if '</head>' not in s:
            return rel, 'skip（</head> が無い）'
        s = s.replace('</head>', beacon(token) + '</head>', 1)

    if s == before:
        return rel, 'そのまま'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)
    return rel, ('入れた' if token is not None else '外した')


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    arg = sys.argv[1]
    token = None if arg == '--remove' else arg
    if token is not None and not re.fullmatch(r'[0-9a-f]{32}', token):
        print('トークンの形が違います（英数字32文字）。Cloudflare の data-cf-beacon の token をそのまま渡してください。')
        sys.exit(1)

    targets = []
    for dirpath, dirnames, filenames in os.walk(R):
        dirnames[:] = [d for d in dirnames if d not in ('.git', '_source', '_tools')]
        if 'index.html' in filenames:
            p = os.path.join(dirpath, 'index.html')
            if os.path.relpath(p, R) not in SKIP:
                targets.append(p)

    done = {}
    for p in sorted(targets):
        rel, how = edit(p, token)
        done[how] = done.get(how, 0) + 1
    # ページを作り直すスクリプトの中のひな形も同じように
    gen = os.path.join(R, 'scripts', 'build_passes_page.py')
    rel, how = edit(gen, token)
    print('ページ:', ', '.join('%s %d件' % (k, v) for k, v in sorted(done.items())))
    print('生成スクリプト:', rel, '→', how)


if __name__ == '__main__':
    main()
