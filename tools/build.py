import json, os, shutil, html, time

VER = time.strftime("%Y%m%d%H%M%S")  # cache-busting stamp for this build

SITE = "https://www.aa-official.com"  # the live address (aa-official.com redirects here)
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the site root (tools/..)

GAP = None  # blank 24px row
HALF_GAP = "__half_gap__"  # a 12px paragraph break

LANGS = {
    "kr": dict(
        lang="ko", dir="kr", label="KR",
        desc="도시를 살아가는 이들을 위한 얼반 테크웨어 브랜드, All About Noirs. CUT 01. URBAN EXOSKELETON",
        intro_w=560, intro_box=540, full_w=538,
        intro=[
            "고유한 세계관 위에 세워진 패션 브랜드.{m}이름 그대로 — 하나의 블랙이 아닌, 수많은 느와르.",
            "어둠 속의 인물과 이야기, 블랙이라는 미학 전체를 옷과 영상, 공간으로 확장한다.",
            "아틀리에 디렉터 KUROSE.K가 이끄는 이 세계는 CUT 01 : URBAN EXOSKELETON을 시작으로 차례로 펼쳐진다.",
        ],
        full_top=658,
        full=[
            "시그니처 디테일, 안곡(ANGOK) 백 케이프 패널.",
            "안으로 휘어 든 동아시아 지붕의 처마를 등에서 팔로 이어지는 곡선의 레이어로 재해석해, 컬렉션 전반에 담았다.",
        ],
        cut=[
            "첫 번째 컬렉션의 테마, URBAN EXOSKELETON.{m}도시의 넘치는 자극으로부터 몸을 조용히 감싸고 지키는 외골격을 옷으로 구현했다.",
            "몸을 드러내기보다 감싸는 디자인 언어 — 정면의 강조보다 균형을 택한다.{m}겹쳐진 레이어와 여백이 형태를 완성하고,{join}",
            "빛을 흡수하는 깊은 블랙이 절제된 밀도를 지킨다.{m}실루엣은 정면이 아닌 — 뒷모습과 움직임 속에서 드러나도록 설계되었다.",
        ],
        cut_wrap=False, cut_w=None,
        stories=[
            (429, "— 동양적 구조", ["완곡히 휘어진 오래된 지붕의 처마, 하늘과 경계를 나누는 선.", "힘을 뺀 곡선의 여유는 AANS의 선으로 옮겨진다."]),
            (429, "— 도시의 감쌈", ["도시에는 늘 누군가의 시선과 소리가 스친다.", "그 틈 사이에서 차갑지만 안전하게 감싸는, 자기만의 도시."]),
            (429, "— 느와르의 밀도", ["비어 보이는 어둠 속엔, 겹겹이 쌓인 시간의 밀도가 감춰져 있다.", "가까이 들여다볼수록 드러나는 블랙, 그것이 느와르다."]),
        ],
    ),
    "en": dict(
        lang="en", dir="", label="EN",
        desc="An urban techwear brand for those who live within the city. All About Noirs. CUT 01. URBAN EXOSKELETON",
        intro_w=684, intro_box=684, full_w=569,
        intro=[
            "A fashion brand built on an original world.{m}As the name says — not one black, but many noirs.",
            "Figures and stories in the dark, the aesthetics of black in its entirety, extended through clothing, film, and space.",
            "Led by atelier director KUROSE.K, the world unfolds in sequence — beginning with CUT 01 : URBAN EXOSKELETON.",
        ],
        full_top=610,
        full=[
            "The signature detail: the ANGOK back cape panel.",
            "The incurved eaves of East Asian roofs, reinterpreted as a curved layer running from{join}",
            "the back to the arm — carried throughout the collection.",
        ],
        cut=[
            "The theme of the first collection: URBAN EXOSKELETON.{m}An exoskeleton, rendered in clothing —{join}",
            "quietly enclosing and guarding the body against the city’s overflow of stimulation.",
            "A design language that wraps the body rather than reveals it — and favors balance over frontal emphasis.",
            "Overlapping layers and empty space complete the form; a deep, light-absorbing black holds its restrained density.",
            "The silhouette is designed to reveal itself not from the front — but from behind, and in motion.",
        ],
        cut_wrap=False, cut_w=None,
        stories=[
            (417, "", ["The eave of an old roof, gently curved,", "drawing a line between itself and the sky.", "That ease in the curve, carried into every line AANS draws."]),
            (426, "", ["The city is never still — always a gaze, always a sound passing through.", "In that gap, a city of one’s own: cold, yet safely held."]),
            (429, "", ["What looks empty is darkness layered, time pressed into density.", "Look closer, and black reveals itself. That is noir."]),
        ],
    ),
    "jp": dict(
        lang="ja", dir="jp", label="JP",
        # title / description / OG and brand h1 reading
        # from the SEO guide (SEO설정가이드_KR.xlsx). Pop-up copy: review once
        # the event is over (Tokyo done; now points to Seoul).
        desc="ALL ABOUT NOIRS（オール・アバウト・ノワールズ）日本公式サイト。独自の世界観の上に築かれた、ファッションブランド。ファーストコレクション「CUT 01. URBAN EXOSKELETON」をご紹介します。次回ポップアップはソウルにて開催予定です。",
        title="ALL ABOUT NOIRS（オール・アバウト・ノワールズ）公式サイト",
        site_name="ALL ABOUT NOIRS",
        intro_w=652, intro_box=540, full_w=538,
        intro=[
            "独自の世界観の上に築かれた、ファッションブランド。{m}その名のとおり — ひとつのブラックではなく、いくつものノワール。",
            "闇の中の人物と物語、ブラックという美学のすべてを、服、映像、空間へと広げていく。",
            "アトリエディレクターKUROSE.Kが率いるこの世界は、CUT 01 : URBAN EXOSKELETONから順に展開していく。",
        ],
        full_top=634,
        full=[
            "シグネチャーディテールは、「ANGOK（アンゴク）」バックケープパネル。",
            "内側へと反る東アジアの屋根の軒を、背中から腕へと続く曲線のレイヤーとして{join}",
            "再解釈し、コレクション全体に通わせた。",
        ],
        cut=[
            "ファーストコレクションのテーマは、URBAN EXOSKELETON。{m}都市にあふれる刺激から、{join}",
            "身体を静かに包み、守る外骨格を服として形にした。",
            "身体を見せるのではなく包み込むデザイン言語 — 正面の強調よりも、バランスを選ぶ。",
            "重なるレイヤーと余白がかたちを完成させ、光を吸い込む深いブラックが抑えられた密度を保つ。",
            "シルエットは正面からではなく — 後ろ姿と動きの中で現れるよう設計されている。",
        ],
        cut_wrap=False, cut_w=None,
        stories=[
            (426, "", ["緩やかに反った古い屋根の軒先、天と境界を分ける線。", "力を抜いた曲線のゆとりは、AANSの線へと移される。"]),
            (426, "", ["都市には常に、誰かの視線と音がすれ違う。", "その隙間で、冷たくも安全に包まれる、自分だけの都市。"]),
            (426, "", ["空白に見える闇の中には、幾重にも積まれた時間の密度が隠れている。", "近づくほどに現れるブラック、それがノワールだ。"]),
        ],
    ),
}

# Default language is EN (site root), then JP, then KR.
LANGS = {k: LANGS[k] for k in ("en", "jp", "kr")}

STORY_EN = ["EASTERN STRUCTURE", "URBAN ENCLOSURE", "NOIR DENSITY"]
STORY_IMG = ["08-2652_A-1", "09-2673_B-1", "08-2608_B-2"]
PRODUCTS = [  # in collection order; photos are img/product-1…9 (Figma PD_list 2668:2491),
              # hover shots img/product-1…9-hover (PD_Hover 2668:2497)
    "Shelter 3Layer Jumper",
    "Shelter 3Layer Jacket",
    "Shelter 3Layer Coat",
    "Exoshell Goose Down Parka",
    "Frame Woven S/S Tee",
    "Frame Waffle L/S Tee",
    "Frame Twill Hoodie",
    "Shelter Nylon Trousers",
    "Shelter Corduroy Trousers",
]


def e(s):
    return html.escape(s, quote=False)


IMG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "images.json")))
SEP = {"ja": ""}
LAZY = ' loading="lazy"'  # Japanese lines rejoin without a space when they reflow


import re as _re_lines
try:
    import budoux  # Japanese phrase segmentation (pip install budoux)
    _JA = budoux.load_default_japanese_parser()
except ImportError:  # without it Japanese lines still build, just without phrase breaks
    _JA = None

# names that must never break across lines
_KEEP = ("All About Noirs", "CUT 01 : URBAN EXOSKELETON", "CUT 01", "KUROSE.K", "디자인 언어")


# names written without spaces that still must not break (held in a nowrap span)
_NOBR = ("「ANGOK（アンゴク）」", "ANGOK（アンゴク）")


def _cjk(text, lang):
    """Escape a line of copy: brand names held together, and (ja) a
    <wbr> at each phrase boundary, so with word-break: keep-all lines only
    break between phrases, never inside a word."""
    for k in _KEEP:
        text = text.replace(k, k.replace(" ", "\u00a0"))
    # a dash stays at the end of its line, never starting the next one
    text = text.replace(" — ", "\u00a0— ")
    for k in _NOBR:
        if k in text:
            head, tail = text.split(k, 1)
            sep = "<wbr>" if lang == "ja" else ""
            return _cjk(head, lang) + sep + f'<span class="nobr">{e(k)}</span>' + sep + _cjk(tail, lang)
    if not text:
        return ""
    if lang == "ja" and _JA:
        return "<wbr>".join(e(seg) for seg in _JA.parse(text))
    # hyphenated words (light-absorbing) don't split at the hyphen
    return _re_lines.sub(r"(?<![\w-])([A-Za-z]+(?:-[A-Za-z]+)+)(?![\w-])", r'<span class="nobr">\1</span>', e(text))


MBR = "{m}"      # phone-only line break (see lines())
MJOIN = "{join}"  # phone-only: run this line on into the next


def lines(items, indent, lang):
    """Design lines -> paragraphs (split on GAP) of .ln spans."""
    pad = " " * indent
    paras, cur = [], []
    gaps = []  # the break kind before each paragraph after the first
    for s in items + [GAP]:
        if s is GAP or s == HALF_GAP:
            if cur:
                paras.append(cur)
                gaps.append(s)
            cur = []
        else:
            cur.append(s)
    sep = SEP.get(lang, " ")
    out = []
    for i, para in enumerate(paras):
        if i:
            half = gaps[i - 1] == HALF_GAP
            out.append(f'{pad}<p class="gap{" gap--half" if half else ""}" aria-hidden="true"></p>')
        # Phone-only line breaks inside the design's lines:
        #   "{m}"    breaks the line here on phones only (a space elsewhere)
        #   "{join}" at a line's end: on phones it runs on into the next line
        # A paragraph that uses them is written out twice — the design's lines
        # (.ln--d, hidden on phones) and the phone lines (.ln--m, phones only)
        # — so each phone line is a block of its own that the browser can
        # balance; display:none keeps the twin out of screen readers.
        esc = lambda t: _cjk(t, lang)  # names held together in every language; ja phrase breaks
        if lang == "ko":
            # Korean design lines run sentences across lines; on phones each
            # sentence is a line of its own instead (then balanced)
            desk = [l.removesuffix(MJOIN).replace(MBR, " ") for l in para]
            flat = " ".join(l.removesuffix(MJOIN).replace(MBR, " ") for l in para)
            phone = [x for x in _re_lines.split(r"(?<=[.!?])\s+", flat) if x]
            spans = sep.join(f'<span class="ln ln--d">{esc(l)}</span>' for l in desk) + sep + \
                sep.join(f'<span class="ln ln--m">{esc(l)}</span>' for l in phone)
        elif any(MBR in l or l.endswith(MJOIN) for l in para):
            desk = [l.removesuffix(MJOIN).replace(MBR, sep or "") for l in para]  # ja: no space
            phone, carry = [], ""
            for l in para:
                parts = l.removesuffix(MJOIN).split(MBR)
                parts[0] = (carry + (sep or "") + parts[0]).strip() if carry else parts[0]  # ja: no space
                if l.endswith(MJOIN):
                    carry = parts.pop()
                else:
                    carry = ""
                phone += parts
            spans = sep.join(f'<span class="ln ln--d">{esc(l)}</span>' for l in desk) + sep + \
                sep.join(f'<span class="ln ln--m">{esc(l)}</span>' for l in phone)
        else:
            spans = sep.join(f'<span class="ln">{esc(l)}</span>' for l in para)
        out.append(f"{pad}<p>{spans}</p>")
    return "\n".join(out)


def img(name, sizes, lazy=True, extra=""):
    m = IMG[name]
    return (f'<img src="{{R}}img/{name}@2x.webp" '
            f'srcset="{{R}}img/{name}@1x.webp {m["w1"]}w, {{R}}img/{name}@2x.webp {m["w2"]}w" '
            f'sizes="{sizes}" width="{m["w2"]}" height="{m["h2"]}" alt=""'
            f'{LAZY if lazy else ""}{extra} />')


THUMB_SIZES = "(max-width: 767px) 100vw, 50vw"


def thumb(name, cls="crop thumb reveal"):
    return (f'<div class="{cls}" style="--fw:704;--fh:938.667">\n'
            f'        {img(name, THUMB_SIZES)}\n'
            f'      </div>')


CUR = ' aria-current="page"'


# GNB logo, inline so its letters can move. On scroll the middle letters slide
# up out of the logo's box while the S glides over to the A; on the way the A
# and S fold flat into the symbol's spine (x 14.8, its axis of symmetry), like
# a book closing, and the symbol (img/symbol.svg) then opens from that spine as
# two 3D leaves, like a book laid open.
import re as _re
SPINE = 14.8
def _logo_svg():
    src = open(os.path.join(OUT, "img", "logo.svg")).read()
    paths = _re.findall(r'<path d="([^"]+)"', src)
    x0 = lambda d: float(_re.match(r"M([\d.]+)", d).group(1))
    paths.sort(key=x0)
    sym = _re.search(r'<path id="logo" d="([^"]+)"', open(os.path.join(OUT, "img", "symbol.svg")).read()).group(1)
    a, s_parts, mid = paths[0], [d for d in paths if x0(d) > 181], [d for d in paths[1:] if x0(d) <= 181]
    p = lambda d: f'<path d="{d}"/>'
    out = ['      <span class="logo" aria-hidden="true">',
           '        <svg class="logo__word" viewBox="0 0 195 20" fill="currentColor">',
           f'          <g class="logo__a"><g class="logo__fold" style="transform-origin:{SPINE}px 10px">{p(a)}</g></g>']
    n = len(mid)
    for i, d in enumerate(mid):
        out.append(f'          <g class="logo__mid" style="--i:{i};--r:{n - 1 - i}">{p(d)}</g>')
    # the S folds into the point that lands on the spine once it has glided
    out.append(f'          <g class="logo__s"><g class="logo__fold" style="transform-origin:{SPINE + 165.41:.2f}px 10px">{"".join(p(d) for d in s_parts)}</g></g>')
    out.append('        </svg>')
    out.append('        <span class="logo__book">')
    out.append(f'          <svg class="logo__leaf logo__leaf--l" viewBox="0 0 {SPINE} 20" fill="currentColor"><path d="{sym}"/></svg>')
    out.append(f'          <svg class="logo__leaf logo__leaf--r" viewBox="{SPINE} 0 {SPINE} 20" fill="currentColor"><path d="{sym}"/></svg>')
    out.append('        </span>')
    out.append('      </span>')
    return "\n".join(out)
LOGO_SVG = _logo_svg()

# Google Analytics 4, first thing in <head> (SEO guide)
GA4 = """  <script async src="https://www.googletagmanager.com/gtag/js?id=G-GPT44CR4KV"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-GPT44CR4KV');
  </script>"""


def page(key):
    L = LANGS[key]
    R = "../" if L["dir"] else ""
    label = lambda k: f"[&nbsp;&nbsp;{LANGS[k]['label']}&nbsp;&nbsp;]"

    # absolute addresses, as link previews and search engines need them
    url = lambda k: f'{SITE}/{LANGS[k]["dir"] + "/" if LANGS[k]["dir"] else ""}'
    alternates = "\n".join(
        [f'  <link rel="alternate" hreflang="{LANGS[k]["lang"]}" href="{url(k)}" />' for k in LANGS]
        + [f'  <link rel="alternate" hreflang="x-default" href="{url("en")}" />'])
    locale = {"en": "en_US", "jp": "ja_JP", "kr": "ko_KR"}
    page_title = L.get("title", "All About Noirs — CUT 01. URBAN EXOSKELETON")
    share = "\n".join([
        f'  <link rel="canonical" href="{url(key)}" />',
        '  <meta property="og:type" content="website" />',
        f'  <meta property="og:site_name" content="{L.get("site_name", "All About Noirs")}" />',
        f'  <meta property="og:url" content="{url(key)}" />',
        f'  <meta property="og:title" content="{e(page_title)}" />',
        f'  <meta property="og:description" content="{e(L["desc"])}" />',
        f'  <meta property="og:image" content="{SITE}/og-image.jpg?v=2" />',
        '  <meta property="og:image:width" content="1200" />',
        '  <meta property="og:image:height" content="630" />',
        '  <meta property="og:image:alt" content="All About Noirs — CUT 01. URBAN EXOSKELETON" />',
        f'  <meta property="og:locale" content="{locale[key]}" />',
    ] + [f'  <meta property="og:locale:alternate" content="{locale[k]}" />' for k in LANGS if k != key] + [
        '  <meta name="twitter:card" content="summary_large_image" />',
        f'  <meta name="twitter:title" content="{e(page_title)}" />',
        f'  <meta name="twitter:description" content="{e(L["desc"])}" />',
        f'  <meta name="twitter:image" content="{SITE}/og-image.jpg?v=2" />',
    ])
    # the brand heading, the same in every language
    brand = '<h2 class="title" data-t="brand">ALL ABOUT NOIRS</h2>'
    # The list holds only the other languages, without brackets.
    menu = "\n".join(
        f'            <li><a href="{R}{LANGS[k]["dir"] + "/" if LANGS[k]["dir"] else ""}index.html" hreflang="{LANGS[k]["lang"]}"'
        f' lang="{LANGS[k]["lang"]}">{LANGS[k]["label"]}</a></li>'
        for k in LANGS if k != key)
    en_font = ""
    jp_font = ('\n  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400&display=swap" />'
               '\n  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-jp.min.css" />'
               if key == "jp" else "")

    stories = []
    for n, ((st, kr_suffix, body), en, img_name) in enumerate(zip(L["stories"], STORY_EN, STORY_IMG), 1):
        title = f'<span class="en">{en}</span>' + (f" {e(kr_suffix)}" if kr_suffix else "")
        stories.append(f'''    <section class="story story--{n}">
      {thumb(img_name)}
      <div class="story__text reveal" data-t="story-{n}" style="--st:{st}">
        <h3 class="story__title">{title}</h3>
        <div class="body">
{lines(body, 10, L["lang"])}
        </div>
      </div>
    </section>''')

    # key visual: five shots shown as a slideshow (main.js). The first is the
    # KV itself and loads right away; the others' sources are filled in once
    # the first screen is up, so they never compete with it
    # Portrait screens get the portrait cut of each shot (the <source>).
    PORTRAIT = "(max-aspect-ratio: 1/1)"
    def kv_slide(i, style):
        v = IMG[f"kv-slide-{i}-v"]
        source = (f'<source media="{PORTRAIT}" srcset="{{R}}img/kv-slide-{i}-v@1x.webp {v["w1"]}w, '
                  f'{{R}}img/kv-slide-{i}-v@2x.webp {v["w2"]}w" sizes="100vw" />')
        tag = img(f"kv-slide-{i}", "100vw", lazy=False,
                  extra=f' class="kv__slide" style="{style}"' + (' fetchpriority="high"' if i == 1 else ""))
        if i > 1:
            source = source.replace(' srcset="', ' data-srcset="')
            tag = tag.replace(' src="', ' data-src="').replace(' srcset="', ' data-srcset="')
        return f"<picture>{source}{tag}</picture>"
    # object-position (landscape --x/--y, portrait --vx/--vy) and, for shot 4,
    # a transform origin on its top edge so the move never crops the head
    kv_slides = "\n".join("          " + kv_slide(i, st) for i, st in enumerate([
        "--x:55%", "--x:62%", "--x:40%", "--x:50%;--y:0%;--vy:0%;--o:50% 0%", "--x:55%"], 1))
    products = "\n".join(f'''          <li class="product">
            <div class="product__media">{img(f"product-{i}", "(max-width: 767px) 48vw, 315px")}{img(f"product-{i}-hover", "(max-width: 767px) 48vw, 315px", extra=' class="product__hover"')}<span class="product__badge" aria-hidden="true">ONLINE RELEASE 01.2027</span></div>
            <p class="product__name">{n}</p>
          </li>''' for i, n in enumerate(PRODUCTS, 1))

    cut_cls = "body cut__body"
    cut_style = " cut--fixed" if L["cut_w"] else ""

    doc = f'''<!doctype html>
<html lang="{L["lang"]}">
<head>
{GA4}
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <!-- status bar / browser chrome tint: the page's black-noise background on average -->
  <meta name="theme-color" content="#101010" />
  <title>{e(page_title)}</title>
  <meta name="description" content="{e(L["desc"])}" />
  <link rel="icon" href="{R}favicon.ico" sizes="48x48" />
  <link rel="icon" href="{R}favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="{R}apple-touch-icon.png" />
  <link rel="manifest" href="{R}site.webmanifest" />
{share}
{alternates}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preconnect" href="https://use.typekit.net" crossorigin />
  <!-- Neue Haas Grotesk Display + Text, Roman 400 / Bold 700 (Adobe Fonts web project) -->
  <link rel="stylesheet" href="https://use.typekit.net/zei5hzd.css" />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500&display=swap" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" />{jp_font}{en_font}
  <link rel="stylesheet" href="{{R}}style.css?v={VER}" />
  <script type="importmap">{{ "imports": {{ "three": "https://unpkg.com/three@0.160.0/build/three.module.min.js" }} }}</script>
  <script>
    // The intro plays until it has been seen through once in this browsing
    // session — then not again (reload, revisit); never on Back/Forward.
    (function () {{
      var nav = performance.getEntriesByType && performance.getEntriesByType("navigation")[0];
      if (nav && nav.type === "back_forward") return;
      try {{
        // set by main.js once the intro has been seen through to the end, so
        // a reload part-way through plays it again
        if (sessionStorage.getItem("aans:intro-seen")) return;
      }} catch (e) {{}}
      document.documentElement.classList.add("intro-active");
    }})();
  </script>
  <script>
    window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
  </script>
  <script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
  <!-- Intro (A_Intro): full-screen layer over the top of the page; see intro/intro.js -->
  <div class="gate" aria-label="All About Noirs — Urban Exoskeleton">
    <canvas class="gate__canvas" aria-hidden="true"></canvas>
    <span class="gate__cursor" aria-hidden="true">Scroll</span>
    <!-- copy builds up one piece at a time (intro/intro.js adds .s1–.s5 to .gate) -->
    <div class="gate__copy">
      <p class="gate__title">
        <span class="gate__word gate__word--first"><span>All About Noirs</span></span>
        <span class="gate__slot gate__slot--rule" aria-hidden="true"><span><span class="gate__rule"></span></span></span>
        <span class="gate__slot gate__slot--word"><span class="gate__word"><span>Urban Exoskeleton</span></span></span>
      </p>
    </div>
  </div>

  <!-- Header: logo + language, blended over whatever scrolls beneath it -->
  <header class="header">
    <a class="header__logo" data-t="logo" href="{{R}}{L["dir"] + "/" if L["dir"] else ""}index.html" aria-label="All About Noirs">
{LOGO_SVG}
    </a>
    <div class="header__right">
      <!-- the online shop opens later (an out-link, so it carries an arrow) -->
      <span class="shop" role="link" aria-disabled="true">SHOP<svg class="shop__arrow" viewBox="0 0 10 10" aria-hidden="true"><path d="M2.5 7.5 7.5 2.5M3.5 2.5h4v4" fill="none" stroke="currentColor" stroke-width="1"/></svg></span>
      <nav class="lang" data-t="lang" aria-label="Language">
        <button class="lang__current" type="button" aria-expanded="false" aria-controls="lang-menu">{label(key)}</button>
        <ul class="lang__menu" id="lang-menu">
{menu}
        </ul>
      </nav>
    </div>
  </header>

  <!-- scroll position (the page's own scrollbar is hidden) -->
  <div class="progress" aria-hidden="true"><span class="progress__thumb"></span></div>

  <main>
    <!-- 00_Key Visual: full viewport, the design's crop kept centered -->
    <section class="kv">
      <div class="kv__media">
        <div class="kv__slides" aria-hidden="true">
{kv_slides}
        </div>
      </div>
      <div class="kv__text">
        <p class="kv__line" style="--b:334;--i:0">CUT 01. URBAN EXOSKELETON</p>
        <p class="kv__line" style="--b:286;--i:1">Eastern Structure</p>
        <p class="kv__line" style="--b:262;--i:2">Urban Enclosure</p>
        <p class="kv__line" style="--b:238;--i:3">Noir Density</p>
        <p class="kv__line" style="--b:50;--i:4">All About Noirs</p>
      </div>
      <!-- release band along the bottom of the visible screen (runs on a loop) -->
      <div class="kv__band" role="note" aria-label="CUT 01 online release: January 2027">
        <div class="kv__band-track" aria-hidden="true">
{"".join('          <span>CUT 01 — ONLINE RELEASE 01.2027</span>' + chr(10) for _ in range(12))}        </div>
      </div>
    </section>

    <!-- 02_Collection Info -->
    <section class="intro reveal">
      {brand}
      <div class="body intro__body" data-t="intro" style="--w:{L["intro_w"]};--box:{L["intro_box"]}">
{lines(L["intro"], 8, L["lang"])}
      </div>
    </section>

    <!-- 01_AANS Info: full-bleed image with overlaid copy -->
    <section class="full">
      <div class="crop full__media" style="--fw:1440;--fh:816">
        {img("04-1633_B-1", "100vw")}
      </div>
      <div class="body full__text" data-t="full" style="--tw:{L["full_w"]}">
{lines(L["full"], 8, L["lang"])}
      </div>
    </section>

    <!-- Lookbook grid -->
    <section class="pair">
      {thumb("02-0533_A-1")}
      {thumb("02-0786_A-1")}
    </section>
    <section class="pair">
      {thumb("03-0896_A-1")}
      {thumb("01-0074_A-1")}
    </section>

    <section class="cut reveal{cut_style}" data-t="cut">
      <h2 class="title">CUT 01. URBAN EXOSKELETON</h2>
      <div class="{cut_cls}">
{lines(L["cut"], 8, L["lang"])}
      </div>
    </section>

    <section class="pair">
      {thumb("07-2338_B-3")}
      {thumb("07-2308_B-2")}
    </section>

    <!-- Story rows: image left, copy right -->
{chr(10).join(stories)}

    <!-- Closing: collection carousel + launch info over the stencil graphic -->
    <section class="outro">
      <div class="outro__graphic" aria-hidden="true">
        {img("footer-graphic", "(max-width: 767px) 180vw, 123vw")}
      </div>

      <div class="collection">
        <h2 class="title collection__title">CUT 01. LINEUP</h2>
        <div class="collection__track" data-drag-scroll data-lenis-prevent-horizontal>
          <ul class="collection__strip">
{products}
          </ul>
        </div>
      </div>

      <div class="launch reveal">
        <div class="launch__lines" data-t="launch-title">
          <p>NEXT POP-UP : OSAKA / SEOUL</p>
        </div>
        <p class="launch__soon">COMING SOON</p>
        <!-- channels: Instagram / email live, the rest not open yet -->
        <div class="social"><a class="social__icon" href="https://www.instagram.com/allaboutnoirs/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><mask id="si-ig"><rect width="24" height="24" fill="#fff"/><circle cx="12" cy="12" r="4.5" fill="none" stroke="#000" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.3" fill="#000"/></mask><g fill="currentColor" mask="url(#si-ig)"><rect x="2" y="2" width="20" height="20" rx="5.6"/></g></svg></a><a class="social__icon" href="https://www.tiktok.com/@allaboutnoirs" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" aria-hidden="true"><path transform="translate(1.5 1.5) scale(0.875)" fill="currentColor" d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a><a class="social__icon" href="https://x.com/allaboutnoirs" target="_blank" rel="noopener" aria-label="X"><svg viewBox="0 0 24 24" aria-hidden="true"><path transform="translate(2.5 2.5) scale(0.792)" fill="currentColor" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a><a class="social__icon" href="mailto:allaboutnoirs@aa-official.com" aria-label="Email allaboutnoirs@aa-official.com"><svg viewBox="0 0 24 24" aria-hidden="true"><mask id="si-mail"><rect width="24" height="24" fill="#fff"/><path d="M3 6 12 13 21 6" fill="none" stroke="#000" stroke-width="1.9" stroke-linejoin="round"/></mask><g fill="currentColor" mask="url(#si-mail)"><rect x="2" y="4.5" width="20" height="15" rx="1.5"/></g></svg></a><span class="social__icon is-off" role="img" aria-label="YouTube (coming soon)"><svg viewBox="0 0 24 24" aria-hidden="true"><mask id="si-yt"><rect width="24" height="24" fill="#fff"/><path d="M9.8 8.9v6.7l5.8-3.35Z" fill="#000"/></mask><g fill="currentColor" mask="url(#si-yt)"><rect x="1.5" y="5" width="21" height="14.5" rx="4"/></g></svg></span><span class="social__icon is-off" role="img" aria-label="Spotify (coming soon)"><svg viewBox="0 0 24 24" aria-hidden="true"><mask id="si-sp"><rect width="24" height="24" fill="#fff"/><path d="M6.2 9.3c3.9-1.15 8.3-.85 11.7 1.05M6.9 12.55c3.2-.9 6.75-.65 9.6.9M7.6 15.6c2.6-.65 5.25-.5 7.55.7" fill="none" stroke="#000" stroke-width="1.75" stroke-linecap="round"/></mask><g fill="currentColor" mask="url(#si-sp)"><circle cx="12" cy="12" r="10.5"/></g></svg></span></div>
      </div>

      <footer class="footer">
        <div class="footer__left">
          <p class="footer__copy">© 2026 All About Noirs</p>
        </div>
        <button class="footer__top" type="button" data-to-top>
          Go to top
          <svg width="8" height="9" viewBox="0 0 7 8" fill="none" aria-hidden="true"><path d="M3.5 7.5V1M1 3.5 3.5 1 6 3.5" stroke="currentColor" stroke-width="0.8"/></svg>
        </button>
      </footer>
    </section>
  </main>

  <script src="https://cdn.jsdelivr.net/npm/lenis@1.3.26/dist/lenis.min.js"></script>
  <script src="{{R}}main.js?v={VER}"></script>
  <script type="module" src="{{R}}intro/intro.js?v={VER}" onerror="window.aansSkipIntro && window.aansSkipIntro()"></script>
</body>
</html>
'''
    return doc.replace("{R}", R)


os.makedirs(OUT, exist_ok=True)

# the intro module's own imports carry the same version
import re
_intro = os.path.join(OUT, "intro", "intro.js")
_src = open(_intro).read()
_src = re.sub(r'from "\./(shaders|logoTexture)\.js(\?v=\w+)?"', lambda m: f'from "./{m.group(1)}.js?v={VER}"', _src)
open(_intro, "w").write(_src)
_lt = os.path.join(OUT, "intro", "logoTexture.js")
_src = open(_lt).read()
_src = re.sub(r'from "\./sdf\.js(\?v=\w+)?"', f'from "./sdf.js?v={VER}"', _src)
open(_lt, "w").write(_src)
for key, L in LANGS.items():
    d = os.path.join(OUT, L["dir"]) if L["dir"] else OUT
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(page(key))
print("built", OUT)
