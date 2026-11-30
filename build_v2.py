#!/usr/bin/env python3
# 재후곤충TV 샵 페이지 생성기
# links-v2.tsv 의 실측 상품 정보로 index.html 을 만듭니다.
# 실행: python3 work/jaehu-shop/build_v2.py
import html
import pathlib

BASE = pathlib.Path(__file__).resolve().parent

# 팁 문구와 이미지 크기 변환은 여기서 관리합니다.
TIPS = {
    1: "장수풍뎅이 한 마리나 사슴벌레 한 쌍을 키우기 딱 좋은 크기입니다.",
    2: "길이가 38cm라 손을 넣지 않고도 젤리와 먹이를 옮길 수 있습니다. 배송비는 별도입니다.",
    3: "안개형이라 바닥재를 흥건하게 적시지 않고 습도만 올려 줍니다.",
    4: "사육통 안 온도와 습도를 눈으로 확인하는 첫 장비입니다.",
    5: "장수풍뎅이와 사슴벌레 유충의 주식입니다. 3L 두 봉이면 중형 사육통을 한 번 채웁니다.",
    6: "50개입이라 한 달치는 넉넉합니다. 곤충마다 젤리 하나씩 꺼내 주면 됩니다.",
    7: "사슴벌레가 알을 낳고 낮에 숨는 나무입니다. 대형은 성충 한 쌍에 알맞습니다.",
    8: "손잡이가 달려 있어 밖에서 잡은 곤충을 그 자리에서 담을 수 있습니다.",
    9: "유충을 한 마리씩 따로 키울 때 쓰는 작은 통 세 개입니다.",
    10: "2단이라 접어서 차에 두고 가볍게 들고 다닐 수 있습니다.",
    11: "아이와 이름을 찾아보며 키우면 관찰 기록이 저절로 남습니다.",
    12: "습도를 잡아 주기 쉬워 사마귀와 거미류 사육에 잘 맞습니다.",
    13: "릴까지 한 세트라 처음 낚시할 때 이것 하나면 시작할 수 있습니다.",
    14: "100m 두 통이면 줄이 끊길 때마다 다시 감아도 넉넉합니다.",
    15: "칸이 나뉘어 있어 바늘과 루어가 섞이지 않습니다.",
    16: "38개입이라 입문용으로 잃어버려도 부담이 적습니다.",
    17: "물고기를 물 밖으로 들어 올릴 때 바늘이 빠지는 일을 줄여 줍니다.",
    18: "편광 렌즈라 수면 반사를 줄여 물속을 더 잘 볼 수 있습니다.",
    19: "바늘 빼기와 줄 자르기를 한 도구로 해결합니다.",
    20: "밤낚시에서 찌의 움직임을 눈으로 확인할 수 있습니다.",
}

CAT_LABEL = {"사육": "곤충 사육", "낚시": "낚시 입문"}
CAT_ICON = {"사육": "🐞", "낚시": "🎣"}


def load_items():
    items = []
    for line in (BASE / "links-v2.tsv").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split("|")
        if len(p) < 7:
            continue
        num, cat, name, price, link, pid, img = p
        if img.startswith("http"):
            img = img.replace("212x212ex", "492x492ex")
        else:
            img = ""
        items.append({
            "num": int(num), "cat": cat, "name": name, "price": price,
            "link": link, "pid": pid, "img": img, "tip": TIPS[int(num)],
        })
    return sorted(items, key=lambda x: x["num"])


def card(it):
    e = html.escape
    cat = it["cat"]
    thumb_inner = (
        f'<img src="{e(it["img"])}" alt="{e(it["name"])} 상품 이미지" width="492" height="492" '
        f'loading="lazy" decoding="async" onerror="this.closest(\'.thumb\').classList.add(\'noimg\')">'
        f'<span class="ph">{CAT_ICON[cat]}</span>'
        if it["img"] else f'<span class="ph">{CAT_ICON[cat]}</span>'
    )
    return f'''      <article class="card" data-cat="{cat}" data-key="{e((it["name"] + " " + it["tip"]).lower())}">
        <a class="thumb{' noimg' if not it["img"] else ''}" href="{e(it["link"])}" target="_blank" rel="sponsored noopener noreferrer" tabindex="-1" aria-hidden="true">
          {thumb_inner}
        </a>
        <div class="body">
          <div class="tags"><span class="num">{it["num"]:02d}</span><span class="chip {cat}">{CAT_LABEL[cat]}</span></div>
          <h3 class="name"><a href="{e(it["link"])}" target="_blank" rel="sponsored noopener noreferrer">{e(it["name"])}</a></h3>
          <p class="tip">{e(it["tip"])}</p>
          <div class="foot">
            <span class="price">{e(it["price"])}</span>
            <a class="buy" href="{e(it["link"])}" target="_blank" rel="sponsored noopener noreferrer">쿠팡에서 보기<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></a>
          </div>
        </div>
      </article>'''


def main():
    items = load_items()
    n_all = len(items)
    n_bug = sum(1 for i in items if i["cat"] == "사육")
    n_fish = sum(1 for i in items if i["cat"] == "낚시")
    cards = "\n".join(card(i) for i in items)

    doc = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>재후곤충TV 용품 모음 | 곤충 사육 {n_bug}종, 낚시 입문 {n_fish}종</title>
<meta name="description" content="재후곤충TV가 영상에서 쓰는 곤충 사육용품 {n_bug}종과 아이와 함께 시작하는 낚시 입문용품 {n_fish}종을 한곳에 모았습니다. 초보자 기준으로 고르고 쓰는 법을 한 줄씩 적었습니다.">
<meta name="theme-color" content="#123321">
<meta property="og:type" content="website">
<meta property="og:site_name" content="재후곤충TV">
<meta property="og:title" content="재후곤충TV 용품 모음 | 곤충 사육 {n_bug}종, 낚시 입문 {n_fish}종">
<meta property="og:description" content="곤충 키우기 준비물부터 첫 낚시 채비까지, 영상에서 쓰는 물건만 골라 담았습니다.">
<meta property="og:image" content="https://azteccu.github.io/jaehu-shop/og.png">
<meta property="og:url" content="https://azteccu.github.io/jaehu-shop/">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://azteccu.github.io/jaehu-shop/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='24' fill='%23123321'/%3E%3Ctext x='50' y='70' font-size='54' text-anchor='middle' fill='%23d7f36b'%3E%F0%9F%90%9E%3C/text%3E%3C/svg%3E">
<style>
  :root{{
    --ink:#11241a;
    --ink-2:#40584a;
    --ink-3:#6b8174;
    --line:#e3ebdf;
    --paper:#f5f8ef;
    --card:#ffffff;
    --green-950:#0c2416;
    --green-900:#123321;
    --green-700:#1d5c3c;
    --green-500:#2f8a56;
    --mint:#e8f4e3;
    --lime:#d7f36b;
    --lime-ink:#1d3208;
    --sand:#f6efe2;
    --radius:20px;
    --shadow:0 10px 26px rgba(16,45,29,.07), 0 2px 6px rgba(16,45,29,.04);
  }}
  *{{box-sizing:border-box;}}
  html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth;}}
  body{{
    margin:0;
    font-family:"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic","맑은 고딕",system-ui,-apple-system,sans-serif;
    color:var(--ink);
    background:var(--paper);
    line-height:1.62;
    word-break:keep-all;
  }}
  a{{color:inherit;}}
  img{{display:block;max-width:100%;}}
  .shell{{max-width:1040px;margin:0 auto;padding:0 16px 56px;}}

  /* 상단 브랜드 */
  .hero{{
    position:relative;overflow:hidden;color:#eef8ea;
    background:
      radial-gradient(120% 90% at 92% 0%,rgba(215,243,107,.22),transparent 58%),
      radial-gradient(90% 80% at 0% 100%,rgba(47,138,86,.55),transparent 62%),
      linear-gradient(152deg,#0c2416 0%,#123321 46%,#1a4c30 100%);
  }}
  .hero:before{{
    content:"";position:absolute;inset:-40% -10% auto auto;width:420px;height:420px;border-radius:50%;
    background:radial-gradient(circle,rgba(215,243,107,.14),transparent 62%);
  }}
  .hero-in{{position:relative;max-width:1040px;margin:0 auto;padding:30px 20px 34px;}}
  .brandrow{{display:flex;align-items:center;justify-content:space-between;gap:12px;}}
  .badge{{
    display:inline-flex;align-items:center;gap:8px;padding:7px 13px;border-radius:999px;
    background:rgba(255,255,255,.10);border:1px solid rgba(215,243,107,.45);
    font-size:12.5px;font-weight:800;letter-spacing:.02em;color:#eafbd0;
  }}
  .badge .dot{{width:7px;height:7px;border-radius:50%;background:var(--lime);box-shadow:0 0 0 4px rgba(215,243,107,.18);}}
  .yt{{
    display:inline-flex;align-items:center;gap:7px;padding:8px 14px;border-radius:999px;
    background:#fff;color:#8d1b12;font-size:12.5px;font-weight:800;text-decoration:none;white-space:nowrap;
  }}
  .yt svg{{width:15px;height:15px;fill:currentColor;}}
  .hero h1{{
    margin:18px 0 10px;font-size:30px;line-height:1.24;letter-spacing:-.025em;font-weight:900;
  }}
  .hero h1 em{{font-style:normal;color:var(--lime);}}
  .hero p{{margin:0;max-width:33em;font-size:14.5px;color:#c9e2c6;}}
  .stats{{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px;}}
  .stat{{
    display:flex;align-items:baseline;gap:6px;padding:9px 14px;border-radius:14px;
    background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);
  }}
  .stat b{{font-size:17px;font-weight:900;color:var(--lime);}}
  .stat span{{font-size:12.5px;color:#cfe6cb;font-weight:600;}}

  /* 필터 바 */
  .toolbar{{
    position:sticky;top:0;z-index:20;padding:10px 16px;
    background:rgba(245,248,239,.92);backdrop-filter:blur(10px);
    border-bottom:1px solid var(--line);
  }}
  .toolbar-in{{max-width:1040px;margin:0 auto;display:flex;flex-wrap:wrap;gap:8px;align-items:center;}}
  .tabs{{display:flex;gap:6px;flex:1 1 auto;min-width:0;}}
  .tab{{
    appearance:none;border:1px solid var(--line);background:#fff;color:var(--ink-2);
    padding:9px 14px;border-radius:999px;font-size:13.5px;font-weight:800;font-family:inherit;
    cursor:pointer;transition:.16s;white-space:nowrap;
  }}
  .tab span{{font-weight:700;opacity:.55;margin-left:4px;font-size:12px;}}
  .tab[aria-selected="true"]{{background:var(--green-900);border-color:var(--green-900);color:#fff;}}
  .tab[aria-selected="true"] span{{opacity:.75;color:var(--lime);}}
  .tab:focus-visible{{outline:2px solid var(--green-500);outline-offset:2px;}}
  .search{{position:relative;flex:1 1 200px;}}
  .search svg{{position:absolute;left:13px;top:50%;transform:translateY(-50%);width:16px;height:16px;stroke:var(--ink-3);fill:none;stroke-width:2;}}
  .search input{{
    width:100%;padding:10px 12px 10px 36px;border-radius:999px;border:1px solid var(--line);
    background:#fff;font-family:inherit;font-size:13.5px;color:var(--ink);
  }}
  .search input:focus{{outline:none;border-color:var(--green-500);box-shadow:0 0 0 3px rgba(47,138,86,.14);}}

  .intro{{margin:22px 2px 14px;}}
  .intro-top{{display:flex;align-items:center;justify-content:space-between;gap:12px;}}
  .intro h2{{margin:0;font-size:17px;font-weight:900;letter-spacing:-.01em;}}
  .intro p{{margin:5px 0 0;font-size:13px;color:var(--ink-3);}}
  .count{{font-size:12.5px;font-weight:800;color:var(--green-700);background:var(--mint);padding:6px 12px;border-radius:999px;}}

  /* 카드 */
  .grid{{display:grid;grid-template-columns:1fr;gap:12px;}}
  .card{{
    display:grid;grid-template-columns:104px 1fr;gap:13px;
    background:var(--card);border:1px solid #e8efe4;border-radius:var(--radius);
    padding:12px;box-shadow:var(--shadow);transition:transform .18s, box-shadow .18s, border-color .18s;
  }}
  .card:hover{{transform:translateY(-2px);border-color:#cfe2c8;box-shadow:0 16px 34px rgba(16,45,29,.10);}}
  .card[hidden]{{display:none;}}
  .thumb{{
    position:relative;width:104px;height:104px;border-radius:14px;overflow:hidden;
    background:linear-gradient(160deg,#f7faf3,#e9f1e3);
    display:flex;align-items:center;justify-content:center;
  }}
  .thumb img{{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply;}}
  .thumb .ph{{display:none;font-size:34px;line-height:1;}}
  .thumb.noimg img{{display:none;}}
  .thumb.noimg .ph{{display:block;}}
  .body{{min-width:0;display:flex;flex-direction:column;}}
  .tags{{display:flex;align-items:center;gap:6px;margin-bottom:5px;}}
  .num{{font-size:11px;font-weight:900;letter-spacing:.06em;color:var(--ink-3);}}
  .chip{{font-size:11px;font-weight:800;padding:3px 9px;border-radius:999px;letter-spacing:.01em;}}
  .chip.사육{{background:#e6f2e0;color:#1e5c33;}}
  .chip.낚시{{background:#e2edf8;color:#1e4f7a;}}
  .name{{margin:0;font-size:15px;line-height:1.38;font-weight:800;letter-spacing:-.01em;}}
  .name a{{text-decoration:none;}}
  .name a:hover{{text-decoration:underline;text-underline-offset:3px;}}
  .tip{{margin:6px 0 0;font-size:12.5px;line-height:1.55;color:var(--ink-2);}}
  .foot{{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:auto;padding-top:10px;}}
  .price{{font-size:15px;font-weight:900;letter-spacing:-.01em;color:var(--green-900);}}
  .buy{{
    display:inline-flex;align-items:center;gap:2px;padding:8px 12px 8px 14px;border-radius:11px;
    background:var(--green-900);color:#fff;font-size:12.5px;font-weight:800;text-decoration:none;white-space:nowrap;
  }}
  .buy svg{{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;}}
  .buy:hover{{background:var(--green-700);}}
  .empty{{display:none;padding:44px 16px;text-align:center;color:var(--ink-3);font-size:14px;background:#fff;border:1px dashed var(--line);border-radius:var(--radius);}}
  .empty.show{{display:block;}}

  /* 채널 안내 */
  .channel{{
    margin-top:28px;border-radius:24px;padding:24px 20px;color:#eaf7e2;
    background:
      radial-gradient(90% 120% at 100% 0%,rgba(215,243,107,.18),transparent 60%),
      linear-gradient(150deg,#0c2416,#1a4a2f);
  }}
  .channel h2{{margin:0 0 6px;font-size:19px;font-weight:900;letter-spacing:-.01em;}}
  .channel p{{margin:0 0 16px;font-size:13.5px;color:#bfdcb9;}}
  .channel a.cta{{
    display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:13px;
    background:var(--lime);color:var(--lime-ink);font-weight:900;font-size:14px;text-decoration:none;
  }}
  .channel a.cta svg{{width:16px;height:16px;fill:currentColor;}}

  /* 고지 */
  .legal{{
    margin-top:20px;padding:16px 18px;border-radius:18px;background:#fff;border:1px solid var(--line);
    font-size:12px;line-height:1.7;color:#5d7266;
  }}
  .legal p{{margin:0;}}
  .legal p + p{{margin-top:7px;}}
  footer{{margin-top:22px;text-align:center;font-size:11.5px;color:#7f9387;line-height:1.75;}}

  @media (max-width:359px){{
    .card{{grid-template-columns:88px 1fr;}}
    .thumb{{width:88px;height:88px;}}
    .tip{{display:none;}}
  }}
  @media (min-width:640px){{
    .shell{{padding:0 24px 64px;}}
    .hero-in{{padding:44px 24px 46px;}}
    .hero h1{{font-size:40px;}}
    .hero p{{font-size:15.5px;}}
    .toolbar{{padding:12px 24px;}}
    .tab{{font-size:14px;padding:10px 16px;}}
    .grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;}}
    .card{{grid-template-columns:1fr;padding:0;overflow:hidden;}}
    .thumb{{width:100%;height:auto;aspect-ratio:1/1;border-radius:0;background:linear-gradient(160deg,#fafcf7,#edf4e8);}}
    .body{{padding:14px 16px 16px;}}
    .name{{font-size:15.5px;}}
    .tip{{font-size:13px;}}
    .intro h2{{font-size:19px;}}
  }}
  @media (min-width:980px){{
    .grid{{grid-template-columns:repeat(3,minmax(0,1fr));}}
    .hero h1{{font-size:44px;}}
  }}
  @media (prefers-reduced-motion:reduce){{
    *{{transition:none !important;scroll-behavior:auto !important;}}
  }}
</style>
</head>
<body>
<header class="hero">
  <div class="hero-in">
    <div class="brandrow">
      <span class="badge"><span class="dot"></span>재후곤충TV SHOP</span>
      <a class="yt" href="https://www.youtube.com/channel/UCoLZ89Qwv_RP8T-9QuLF73Q" target="_blank" rel="noopener">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 12s0-3.7-.5-5.4a2.7 2.7 0 0 0-1.9-1.9C18.9 4.2 12 4.2 12 4.2s-6.9 0-8.6.5A2.7 2.7 0 0 0 1.5 6.6C1 8.3 1 12 1 12s0 3.7.5 5.4a2.7 2.7 0 0 0 1.9 1.9c1.7.5 8.6.5 8.6.5s6.9 0 8.6-.5a2.7 2.7 0 0 0 1.9-1.9C23 15.7 23 12 23 12zM9.8 15.5v-7l6 3.5-6 3.5z"/></svg>
        유튜브 채널
      </a>
    </div>
    <h1>곤충 키우기부터<br><em>첫 낚시</em>까지 한 번에</h1>
    <p>영상에서 직접 쓰는 물건만 골랐습니다. 사육용품 {n_bug}종은 처음 키우는 분의 순서대로, 낚시용품 {n_fish}종은 첫 출조 채비 순서대로 담았습니다.</p>
    <div class="stats">
      <span class="stat"><b>{n_all}</b><span>종 모음</span></span>
      <span class="stat"><b>{n_bug}</b><span>곤충 사육</span></span>
      <span class="stat"><b>{n_fish}</b><span>낚시 입문</span></span>
    </div>
  </div>
</header>

<div class="toolbar">
  <div class="toolbar-in">
    <div class="tabs" role="tablist" aria-label="카테고리">
      <button class="tab" role="tab" data-filter="all" aria-selected="true">전체 <span>{n_all}</span></button>
      <button class="tab" role="tab" data-filter="사육" aria-selected="false">곤충 사육 <span>{n_bug}</span></button>
      <button class="tab" role="tab" data-filter="낚시" aria-selected="false">낚시 입문 <span>{n_fish}</span></button>
    </div>
    <div class="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
      <input id="q" type="search" placeholder="상품 이름으로 찾기 (예: 젤리, 낚싯대)" autocomplete="off" aria-label="상품 검색">
    </div>
  </div>
</div>

<main class="shell">
  <div class="intro">
    <div class="intro-top">
      <h2 id="listTitle">전체 상품</h2>
      <span class="count" id="countText">{n_all}종 보기</span>
    </div>
    <p>가격은 2026년 11월 30일 기준이고, 카드를 누르면 쿠팡 상품 페이지로 이동합니다.</p>
  </div>

  <div class="grid" id="grid">
{cards}
  </div>
  <div class="empty" id="empty">찾는 상품이 없습니다. 다른 단어로 검색해 보세요.</div>

  <section class="channel">
    <h2>영상으로 쓰는 법 보기</h2>
    <p>사육통 세팅부터 먹이 주기, 첫 낚시 채비까지 재후곤충TV에서 하나씩 보여드립니다.</p>
    <a class="cta" href="https://www.youtube.com/channel/UCoLZ89Qwv_RP8T-9QuLF73Q" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 12s0-3.7-.5-5.4a2.7 2.7 0 0 0-1.9-1.9C18.9 4.2 12 4.2 12 4.2s-6.9 0-8.6.5A2.7 2.7 0 0 0 1.5 6.6C1 8.3 1 12 1 12s0 3.7.5 5.4a2.7 2.7 0 0 0 1.9 1.9c1.7.5 8.6.5 8.6.5s6.9 0 8.6-.5a2.7 2.7 0 0 0 1.9-1.9C23 15.7 23 12 23 12zM9.8 15.5v-7l6 3.5-6 3.5z"/></svg>
      재후곤충TV 채널 바로가기
    </a>
  </section>

  <div class="legal">
    <p>이 페이지는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
    <p>표시한 가격과 배송 조건은 2026년 11월 30일 쿠팡파트너스에서 확인한 값이며, 판매처 사정에 따라 달라질 수 있습니다. 결제 전에 쿠팡 상품 페이지에서 확인해 주세요.</p>
  </div>

  <footer>재후곤충TV 용품 모음<br>문의는 유튜브 영상 댓글로 남겨 주세요.</footer>
</main>

<script>
(function () {{
  var grid = document.getElementById('grid');
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  var q = document.getElementById('q');
  var empty = document.getElementById('empty');
  var countText = document.getElementById('countText');
  var listTitle = document.getElementById('listTitle');
  var filter = 'all';

  function apply() {{
    var term = (q.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {{
      var okCat = filter === 'all' || c.dataset.cat === filter;
      var okTerm = !term || c.dataset.key.indexOf(term) !== -1;
      var ok = okCat && okTerm;
      c.hidden = !ok;
      if (ok) shown++;
    }});
    countText.textContent = shown + '종 보기';
    empty.classList.toggle('show', shown === 0);
    listTitle.textContent = (filter === 'all' ? '전체 상품' : (filter === '사육' ? '곤충 사육' : '낚시 입문'));
  }}

  tabs.forEach(function (t) {{
    t.addEventListener('click', function () {{
      filter = t.dataset.filter;
      tabs.forEach(function (x) {{ x.setAttribute('aria-selected', String(x === t)); }});
      apply();
    }});
  }});
  q.addEventListener('input', apply);
  apply();
}})();
</script>
</body>
</html>
'''
    (BASE / "index.html").write_text(doc, encoding="utf-8")
    print("wrote", BASE / "index.html", len(doc), "bytes,", n_all, "items")


if __name__ == "__main__":
    main()
