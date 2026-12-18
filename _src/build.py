# -*- coding: utf-8 -*-
import json, os, shutil, html
from urllib.parse import quote
from data import SITE, CATS, STORES, MAIN_FAQ

OUT = os.path.join(os.path.dirname(__file__), "site")
D = SITE["domain"]
TEL = SITE["phone"].replace("-", "")
E = html.escape

def url(path): return D + path
def store_path(s): return "/store/" + s["slug"]
def cat_path(c): return "/" + CATS[c]["slug"]

def jsonld(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"

def address():
    return {"@type": "PostalAddress", "streetAddress": SITE["street"] + " 골든타워", "addressLocality": "강서구",
            "addressRegion": "서울특별시", "addressCountry": "KR"}

def head(title, desc, path, img, graph, kw):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="{E(kw)}">
<link rel="canonical" href="{url(path)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url(path)}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0f14">
<meta name="format-detection" content="telephone=no">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script>
  window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
</script>
<script defer src="/_vercel/insights/script.js"></script>
{jsonld(graph)}
</head>
<body>
<header class="hd"><div class="wrap">
<a class="logo" href="/"><b>GOLDEN</b> TOWER</a>
<nav class="nav" aria-label="종목">
<a href="/">전체</a>
<a href="/hyper-public">하이퍼블릭</a>
<a href="/shirtroom">셔츠룸</a>
<a href="/gender-bar">젠더바</a>
</nav>
<a class="hcall" href="tel:{TEL}">📞 {SITE['phone']}</a>
</div></header>
"""

def footer():
    hy = "".join(f'<li><a href="{store_path(s)}">{s["kw"]}</a></li>' for s in STORES if s["cat"] == "hyper")
    sh = "".join(f'<li><a href="{store_path(s)}">{s["kw"]}</a></li>' for s in STORES if s["cat"] != "hyper")
    return f"""<footer class="ft"><div class="wrap">
<div class="cols">
<div><h4>{SITE['name']}</h4>
<p>{SITE['address']}<br>({SITE['address_jibun']}) · {SITE['station']} 인근</p>
<p style="margin-top:8px">통합 예약 상담 <a href="tel:{TEL}">{SITE['phone']}</a></p></div>
<div><h4>종목별 보기</h4><ul>
<li><a href="/">골든타워 노래방 전체</a></li>
<li><a href="/hyper-public">마곡 하이퍼블릭</a></li>
<li><a href="/shirtroom">마곡 셔츠룸</a></li>
<li><a href="/gender-bar">마곡 젠더바</a></li></ul></div>
<div><h4>하이퍼블릭</h4><ul>{hy}</ul></div>
<div><h4>셔츠룸·젠더바</h4><ul>{sh}</ul></div>
</div>
<p class="copy">본 사이트는 골든타워 입점 업소를 소개하고 예약 상담을 연결하는 안내 사이트입니다. 010-2823-1185는 통합 예약 상담 번호이며, 업소별 운영 여부·가격은 상담 시 안내합니다. 만 19세 미만은 이용할 수 없습니다. 음주 후 운전은 절대 하지 마세요.<br>© 2026 {SITE['name']} · magokgoldentower.co.kr</p>
</div></footer>
<a class="fcall" href="tel:{TEL}">📞 예약 상담 {SITE['phone']}</a>
"""

def bc_html(items):
    parts = []
    for i, (name, path) in enumerate(items):
        parts.append(f'<a href="{path}">{name}</a>' if i < len(items) - 1 else f'<b>{name}</b>')
    return '<nav class="bc wrap" aria-label="breadcrumb">' + "<span>›</span>".join(parts) + "</nav>"

def bc_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}

def faq_ld(faq, path):
    return {"@type": "FAQPage", "@id": url(path) + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq):
    return '<div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq) + "</div>"

def card(s):
    c = CATS[s["cat"]]
    return f"""<article class="card" data-cat="{s['cat']}">
<span class="badge b-{s['cat']}">{c['name']}</span>
<h3><a href="{store_path(s)}">{s['name']}</a></h3>
<p>{s['tag']}<br><span style="font-size:13px">추천: {' · '.join(s['fit'][:2])}</span></p>
<span class="more">{s['kw']} 자세히 →</span>
</article>"""

def map_html(label):
    q = quote(SITE["address"].replace(" 골든타워", ""))
    return f"""<div class="map"><iframe src="https://maps.google.com/maps?q={q}&z=17&output=embed" loading="lazy" title="{E(label)} 지도" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p class="mut" style="margin-top:10px">{SITE['address']} ({SITE['address_jibun']}) · {SITE['station']}에서 도보 이동 · <a href="https://map.naver.com/p/search/{q}" rel="nofollow noopener" target="_blank">네이버 지도</a> · <a href="https://map.kakao.com/?q={q}" rel="nofollow noopener" target="_blank">카카오맵</a></p>"""

def website_ld():
    return [
        {"@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": SITE["name"], "inLanguage": "ko-KR",
         "publisher": {"@id": D + "/#org"}},
        {"@type": "Organization", "@id": D + "/#org", "name": SITE["name"], "url": D + "/",
         "contactPoint": {"@type": "ContactPoint", "telephone": SITE["phone_intl"], "contactType": "reservations",
                          "areaServed": "KR", "availableLanguage": "Korean"}},
    ]

def biz_ld(s):
    c = CATS[s["cat"]]
    return {"@type": ["NightClub", "LocalBusiness"], "@id": url(store_path(s)) + "#biz",
            "name": f"{s['name']} ({c['name']})", "alternateName": s["kw"],
            "description": s["intro"][0], "url": url(store_path(s)),
            "telephone": SITE["phone_intl"], "image": [SITE["img_room1"], SITE["img_room2"], SITE["img_building"]],
            "address": address(), "containedInPlace": {"@id": D + "/#building"},
            "hasMap": "https://map.naver.com/p/search/" + quote(SITE["address"]),
            "audience": {"@type": "PeopleAudience", "suggestedMinAge": 19}}

def building_ld():
    return {"@type": "Place", "@id": D + "/#building", "name": "마곡 골든타워", "address": address(),
            "image": SITE["img_building"],
            "containsPlace": [{"@id": url(store_path(s)) + "#biz"} for s in STORES]}

def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/") + ".html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)

# ---------- 메인 ----------
def build_main():
    path = "/"
    title = "골든타워 노래방 | 마곡·발산 하이퍼블릭·셔츠룸 10곳 총정리"
    desc = "골든타워 노래방 10곳을 한 페이지에 정리했습니다. 발산역 마곡 골든타워의 하이퍼블릭 6곳, 셔츠룸 3곳, 젠더바 1곳의 분위기와 추천 모임, 이용 순서, 찾아오는 길을 비교하고 010-2823-1185로 바로 예약 상담하세요."
    kw = "골든타워 노래방, 마곡 노래방, 발산 노래방, 마곡 골든타워, 마곡 하이퍼블릭, 마곡 셔츠룸, 발산역 노래방"
    graph = website_ld() + [
        {"@type": "WebPage", "@id": D + "/#webpage", "url": D + "/", "name": title, "description": desc,
         "isPartOf": {"@id": D + "/#website"}, "about": {"@id": D + "/#building"}, "inLanguage": "ko-KR",
         "dateModified": SITE["updated"], "primaryImageOfPage": SITE["img_building"]},
        building_ld(),
        {"@type": "ItemList", "name": "골든타워 노래방 업소 목록", "numberOfItems": len(STORES),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["kw"], "url": url(store_path(s))}
                             for i, s in enumerate(STORES)]},
        faq_ld(MAIN_FAQ, "/"),
    ]
    nh = sum(1 for s in STORES if s["cat"] == "hyper")
    ns = sum(1 for s in STORES if s["cat"] == "shirt")
    ng = sum(1 for s in STORES if s["cat"] == "gender")
    cards = "\n".join(card(s) for s in STORES)
    cats = "".join(f"""<div class="cat"><span class="n">{n}곳</span><h3><a href="{cat_path(k)}">{CATS[k]['kw']}</a></h3><p class="mut">{CATS[k]['about'][:92]}…</p></div>"""
                   for k, n in (("hyper", nh), ("shirt", ns), ("gender", ng)))
    body = f"""<section class="hero has-img" style="--hero:url('{SITE['img_building']}')"><div class="wrap">
<span class="eyebrow">발산역 · 마곡중앙6로 89</span>
<h1>골든타워 노래방<br><em>10곳</em> 한눈에 비교</h1>
<p class="sub">골든타워 노래방은 5호선 발산역 앞 한 건물에 하이퍼블릭·셔츠룸·젠더바가 모여 있어, 모임 성격에 맞는 곳을 골라 바로 이동할 수 있는 마곡 최대 규모의 룸 가라오케 타운입니다.</p>
<div class="cta"><a class="btn btn-g" href="tel:{TEL}">📞 {SITE['phone']} 예약 상담</a><a class="btn btn-o" href="#stores">업소 목록 보기</a></div>
<div class="stats"><span>하이퍼블릭 <b>{nh}</b></span><span>셔츠룸 <b>{ns}</b></span><span>젠더바 <b>{ng}</b></span><span>{SITE['station']} 도보</span></div>
</div></section>
<main>
<section><div class="wrap">
<h2>골든타워 노래방이란</h2>
<p class="lead">마곡 골든타워는 강서구 마곡중앙6로 89에 있는 상업 건물로, 마곡·발산 일대에서 룸 가라오케가 가장 많이 모여 있는 곳입니다. 마곡 산업단지와 오피스 상권 바로 옆이라 평일에는 회식과 거래처 접대 손님, 주말에는 친구 모임 손님이 꾸준히 찾습니다.</p>
<p>한 건물 안에 여러 업소가 함께 있다는 점이 가장 큰 장점입니다. 1차 식사를 마치고 발산역에서 걸어와 골든타워 앞에서 상담하면, 인원과 분위기에 맞는 업소를 바로 안내받을 수 있습니다. 원하는 업소가 만석이어도 같은 건물 안 다른 업소로 옮기면 되니 이동 부담도 없습니다.</p>
<div class="cats">{cats}</div>
</div></section>
<section id="stores"><div class="wrap">
<h2>골든타워 노래방 업소 목록</h2>
<p>종목을 눌러 원하는 업소만 골라 보세요. 업소 이름을 누르면 분위기, 추천 모임, 이용 순서와 자주 묻는 질문을 정리한 상세 페이지로 이동합니다.</p>
<div class="ctabs" role="group" aria-label="종목 필터">
<button type="button" data-f="all" aria-pressed="true">전체 {len(STORES)}</button>
<button type="button" data-f="hyper" aria-pressed="false">하이퍼블릭 {nh}</button>
<button type="button" data-f="shirt" aria-pressed="false">셔츠룸 {ns}</button>
<button type="button" data-f="gender" aria-pressed="false">젠더바 {ng}</button>
</div>
<div class="grid" id="grid">
{cards}
</div>
</div></section>
<section><div class="wrap">
<h2>모임별 골든타워 업소 고르는 법</h2>
<div class="tbl-w"><table>
<tr><th>모임 성격</th><td>먼저 볼 업소</td></tr>
<tr><th>10명 이상 단체 회식</th><td><a href="/store/party24">파티24</a> · <a href="/store/holic">홀릭</a></td></tr>
<tr><th>거래처 접대</th><td><a href="/store/casting">캐스팅</a> · <a href="/store/michelin">미슐랭</a></td></tr>
<tr><th>퇴근 후 빠른 2차</th><td><a href="/store/hotissue">핫이슈</a> · <a href="/store/dopamine">도파민</a></td></tr>
<tr><th>친구끼리 편한 자리</th><td><a href="/store/some">썸</a> · <a href="/store/picnic">소풍</a></td></tr>
<tr><th>조용한 프라이빗 룸</th><td><a href="/store/thedoor">더도어</a></td></tr>
<tr><th>색다른 2차</th><td><a href="/store/girlfriend">여자친구 젠더바</a></td></tr>
</table></div>
</div></section>
<section><div class="wrap">
<h2>골든타워 노래방 예약과 이용 팁</h2>
<h3>도착 30분 전에 전화하기</h3>
<p>인원, 도착 시간, 원하는 분위기와 예산을 {SITE['phone']}로 알려 주시면 조건에 맞는 업소를 비교해 안내하고 룸을 미리 잡아 둡니다. 금·토요일과 월말 회식 시즌은 특히 미리 연락하는 것이 좋습니다.</p>
<h3>가격은 상담으로 확인하기</h3>
<p>골든타워 업소들은 요일·시간대·주류 구성에 따라 주대가 달라집니다. 정확하지 않은 가격표를 보고 오기보다 인원과 예산을 말씀해 주시는 편이 가장 정확하고 합리적입니다.</p>
<h3>귀가 방법 미리 정하기</h3>
<p>발산역 막차 시간과 대리운전, 택시 승차 위치를 미리 확인해 두세요. 음주 후 운전은 절대 하지 마세요.</p>
<div class="photos">
<figure><img src="{SITE['img_building']}" alt="골든타워 노래방 건물 외관 마곡 발산역" loading="lazy" width="800" height="600"><figcaption>골든타워 건물 외관</figcaption></figure>
<figure><img src="{SITE['img_room1']}" alt="골든타워 노래방 룸 내부" loading="lazy" width="800" height="600"><figcaption>룸 내부 예시</figcaption></figure>
<figure><img src="{SITE['img_room2']}" alt="골든타워 노래방 단체룸 내부" loading="lazy" width="800" height="600"><figcaption>단체룸 예시</figcaption></figure>
</div>
</div></section>
<section><div class="wrap">
<h2>골든타워 노래방 찾아오는 길</h2>
{map_html("골든타워 노래방")}
</div></section>
<section><div class="wrap">
<h2>골든타워 노래방 자주 묻는 질문</h2>
{faq_html(MAIN_FAQ)}
<p class="notice">만 19세 미만 출입 금지 · 010-2823-1185는 골든타워 업소 통합 예약 상담 번호입니다.</p>
</div></section>
</main>
<script>
document.querySelectorAll('.ctabs button').forEach(function(b){{b.addEventListener('click',function(){{
var f=b.dataset.f;document.querySelectorAll('.ctabs button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});
document.querySelectorAll('#grid .card').forEach(function(c){{c.style.display=(f==='all'||c.dataset.cat===f)?'':'none'}});}})}});
</script>"""
    write(path, head(title, desc, path, SITE["img_building"], graph, kw) + body + footer() + "</body></html>")

# ---------- 종목 ----------
def build_cat(k):
    c = CATS[k]; path = cat_path(k)
    items = [s for s in STORES if s["cat"] == k]
    crumbs = [("골든타워 노래방", "/"), (c["kw"], path)]
    faq = [
        (f"{c['kw']}은 몇 곳인가요?", f"골든타워에는 {c['name']} {len(items)}곳(" + "·".join(s['name'] for s in items) + ")이 있습니다."),
        (f"{c['kw']} 예약은 어떻게 하나요?", f"010-2823-1185로 인원과 도착 시간을 알려 주시면 {c['name']} 중 맞는 곳을 안내하고 자리를 잡아 드립니다."),
        (f"{c['kw']} 가격은 어떻게 되나요?", c["price"]),
    ]
    graph = website_ld() + [
        {"@type": "CollectionPage", "@id": url(path) + "#webpage", "url": url(path), "name": c["title"],
         "description": c["desc"], "isPartOf": {"@id": D + "/#website"}, "inLanguage": "ko-KR", "dateModified": SITE["updated"]},
        bc_ld(crumbs),
        {"@type": "ItemList", "name": c["kw"] + " 목록", "numberOfItems": len(items),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["kw"], "url": url(store_path(s))} for i, s in enumerate(items)]},
        faq_ld(faq, path),
    ]
    others = "".join(f'<a class="btn btn-o" href="{cat_path(o)}">{CATS[o]["kw"]} 보기</a>' for o in CATS if o != k)
    steps = "".join(f"<li>{x}</li>" for x in c["steps"])
    body = f"""<section class="hero"><div class="wrap">
<span class="eyebrow">골든타워 · {c['name']} {len(items)}곳</span>
<h1>{c['kw']}</h1>
<p class="sub">{c['lead']}</p>
<div class="cta"><a class="btn btn-g" href="tel:{TEL}">📞 {SITE['phone']} 예약 상담</a><a class="btn btn-o" href="/">골든타워 노래방 전체</a></div>
</div></section>
{bc_html(crumbs)}
<main>
<section><div class="wrap">
<h2>{c['kw']} 업소 {len(items)}곳</h2>
<div class="grid">{''.join(card(s) for s in items)}</div>
</div></section>
<section><div class="wrap">
<h2>{c['kw']} 특징</h2>
<p class="lead">{c['about']}</p>
</div></section>
<section><div class="wrap">
<h2>{c['kw']} 이용 순서</h2>
<ol class="steps">{steps}</ol>
<h3>가격 안내</h3><p>{c['price']}</p>
</div></section>
<section><div class="wrap">
<h2>{c['kw']} 자주 묻는 질문</h2>
{faq_html(faq)}
<div class="cta">{others}</div>
</div></section>
</main>"""
    write(path, head(c["title"], c["desc"], path, SITE["img_building"], graph, f"{c['kw']}, 발산 {c['name']}, 골든타워 {c['name']}, 골든타워 노래방") + body + footer() + "</body></html>")

# ---------- 업소 ----------
def build_store(s):
    c = CATS[s["cat"]]; path = store_path(s)
    crumbs = [("골든타워 노래방", "/"), (c["kw"], cat_path(s["cat"])), (s["name"], path)]
    title = f"{s['kw']} | 골든타워 발산역 예약 안내"
    desc = f"{s['kw']} — {s['tag']}. 골든타워({SITE['street']}) {SITE['station']} 인근, 분위기와 추천 모임, 이용 순서, 찾아오는 길, 자주 묻는 질문을 정리했습니다. 예약 상담 010-2823-1185."
    graph = website_ld() + [
        {"@type": "WebPage", "@id": url(path) + "#webpage", "url": url(path), "name": title, "description": desc,
         "isPartOf": {"@id": D + "/#website"}, "about": {"@id": url(path) + "#biz"}, "inLanguage": "ko-KR",
         "dateModified": SITE["updated"], "primaryImageOfPage": SITE["img_room1"]},
        bc_ld(crumbs), biz_ld(s), faq_ld(s["faq"], path),
    ]
    lead_class = ' class="lead"'
    intro = "".join(f"<p{lead_class if i == 0 else ''}>{p}</p>" for i, p in enumerate(s["intro"]))
    fit = "".join(f"<li>{x}</li>" for x in s["fit"])
    steps = "".join(f"<li>{x}</li>" for x in c["steps"])
    same = [x for x in STORES if x["cat"] == s["cat"] and x is not s]
    other = [x for x in STORES if x["cat"] != s["cat"]][:3 if same else 6]
    rel = "".join(card(x) for x in (same + other)[:6])
    body = f"""<section class="hero"><div class="wrap">
<span class="eyebrow">골든타워 {c['name']} · {SITE['station']}</span>
<h1>{s['kw']}</h1>
<p class="sub">{s['tag']}</p>
<div class="cta"><a class="btn btn-g" href="tel:{TEL}">📞 {SITE['phone']} 예약 상담</a><a class="btn btn-o" href="sms:{TEL}">💬 문자 문의</a></div>
</div></section>
{bc_html(crumbs)}
<main>
<section><div class="wrap">
<h2>{s['kw']} 소개</h2>
{intro}
<div class="tbl-w"><table>
<tr><th>업소명</th><td>{s['name']}</td></tr>
<tr><th>종목</th><td><a href="{cat_path(s['cat'])}">{c['kw']}</a></td></tr>
<tr><th>위치</th><td>{SITE['address']}<br><span class="mut">{SITE['address_jibun']}</span></td></tr>
<tr><th>가까운 역</th><td>{SITE['station']}</td></tr>
<tr><th>예약 상담</th><td><a href="tel:{TEL}">{SITE['phone']}</a> (골든타워 통합 예약)</td></tr>
<tr><th>영업시간</th><td>저녁 영업 · 당일 운영 여부와 룸 상황은 전화로 확인</td></tr>
<tr><th>이용 연령</th><td>만 19세 이상</td></tr>
</table></div>
</div></section>
<section><div class="wrap">
<h2>{s['kw']} 이런 모임에 추천</h2>
<ul class="fit">{fit}</ul>
</div></section>
<section><div class="wrap">
<h2>{s['kw']} 이용 순서와 가격</h2>
<ol class="steps">{steps}</ol>
<p style="margin-top:18px">{c['price']}</p>
</div></section>
<section><div class="wrap">
<h2>{s['kw']} 사진</h2>
<div class="photos">
<figure><img src="{SITE['img_room1']}" alt="{s['kw']} 룸 내부" loading="lazy" width="800" height="600"><figcaption>{s['name']} 룸 예시</figcaption></figure>
<figure><img src="{SITE['img_room2']}" alt="{s['kw']} 단체룸" loading="lazy" width="800" height="600"><figcaption>단체룸 예시</figcaption></figure>
<figure><img src="{SITE['img_building']}" alt="{s['kw']} 골든타워 건물 외관" loading="lazy" width="800" height="600"><figcaption>골든타워 건물</figcaption></figure>
</div>
</div></section>
<section><div class="wrap">
<h2>{s['kw']} 찾아오는 길</h2>
{map_html(s['kw'])}
</div></section>
<section><div class="wrap">
<h2>{s['kw']} 자주 묻는 질문</h2>
{faq_html(s['faq'])}
</div></section>
<section><div class="wrap">
<h2>골든타워의 다른 업소</h2>
<p>같은 건물 안에서 분위기를 비교해 보세요. 전체 목록은 <a href="/">골든타워 노래방</a>에서, 종목별 비교는 <a href="{cat_path(s['cat'])}">{c['kw']}</a> 페이지에서 볼 수 있습니다.</p>
<div class="grid" style="margin-top:18px">{rel}</div>
</div></section>
</main>"""
    write(path, head(title, desc, path, SITE["img_room1"], graph, f"{s['kw']}, {s['name']} {c['name']}, 골든타워 {s['name']}, {c['kw']}, 골든타워 노래방") + body + footer() + "</body></html>")

def build_misc():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(os.path.dirname(__file__), "style.css"), os.path.join(OUT, "assets", "style.css"))
    paths = ["/"] + [cat_path(k) for k in CATS] + [store_path(s) for s in STORES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in paths:
        pr = "1.0" if p == "/" else ("0.9" if p.count("/") == 1 else "0.8")
        sm.append(f"<url><loc>{url(p) if p != '/' else D + '/'}</loc><lastmod>{SITE['updated']}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps({
        "cleanUrls": True, "trailingSlash": False,
        "redirects": [{"source": "/index", "destination": "/", "permanent": True}],
        "headers": [{"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=604800"}]}]
    }, indent=2))
    for fn in ("favicon.svg","favicon.ico","apple-touch-icon.png","icon-192.png","icon-512.png"):
        shutil.copy(os.path.join(os.path.dirname(__file__), "fav", fn), os.path.join(OUT, fn))
    open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps({"name": SITE["name"], "short_name": "골든타워", "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#0d0f14", "background_color": "#0d0f14", "display": "standalone", "start_url": "/"}, ensure_ascii=False))
    nf = head("페이지를 찾을 수 없습니다 | 골든타워 노래방", "요청한 페이지를 찾을 수 없습니다.", "/404", SITE["img_building"], website_ld(), "골든타워 노래방")
    nf = nf.replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
    nf += f'<main><section class="hero"><div class="wrap"><h1>페이지를 찾을 수 없습니다</h1><p class="sub">주소가 바뀌었을 수 있습니다. <a href="/">골든타워 노래방 전체 목록</a>에서 업소를 찾아보세요.</p></div></section></main>' + footer() + "</body></html>"
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(nf)
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write(README)

README = """# magokgoldentower.co.kr — 골든타워 노래방 가이드

정적 HTML 사이트입니다. 빌드 과정 없이 이 폴더를 그대로 GitHub에 올리고 Vercel에 연결하면 됩니다.

## 배포
1. GitHub에서 새 저장소를 만들고 이 폴더의 파일을 모두 올립니다.
2. Vercel → Add New → Project → 저장소 선택 → Framework Preset은 **Other**, Build Command는 비워 둔 채 Deploy.
3. Vercel → Settings → Domains에 `magokgoldentower.co.kr`과 `www.magokgoldentower.co.kr`을 추가합니다.
   도메인 업체 DNS에 Vercel이 안내하는 A 레코드(루트)와 CNAME(www)을 넣습니다.
4. Google Search Console에 도메인 속성을 등록하고 `https://magokgoldentower.co.kr/sitemap.xml`을 제출합니다.

## 구조
- `/` 메인 (골든타워 노래방 전체)
- `/hyper-public`, `/shirtroom`, `/gender-bar` 종목 페이지
- `/store/<slug>` 업소 상세 10개
- `vercel.json`: `.html` 없는 주소(cleanUrls)
"""

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    build_main()
    for k in CATS: build_cat(k)
    for s in STORES: build_store(s)
    build_misc()
    print("ok", sum(len(f) for _, _, f in os.walk(OUT)), "files")
