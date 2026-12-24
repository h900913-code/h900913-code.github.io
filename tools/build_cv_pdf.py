# -*- coding: utf-8 -*-
"""cv.json(SSoT) -> 문서형 학술 CV HTML(한/영) -> Chrome/Edge headless로 PDF 렌더.

실행: python tools/build_cv_pdf.py   (stdlib만 사용, node 불필요; Chrome 또는 Edge 필요)
출력: exports/Park_Jeonghyeon_CV_ko.pdf, exports/Park_Jeonghyeon_CV_en.pdf
      (+ 중간 렌더 소스 exports/cv_ko.html, exports/cv_en.html)

실적을 바꾸려면 src/_data/cv.json 한 곳만 고치고 이 스크립트를 다시 돌리면 된다.
"""
import json, os, sys, html as _html, subprocess, shutil, tempfile, re
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
CV = ROOT / "src" / "_data" / "cv.json"
OUT = ROOT / "exports"
OUT.mkdir(exist_ok=True)
d = json.load(open(CV, encoding="utf-8"))

MONTHS = ["", "Jan.", "Feb.", "Mar.", "Apr.", "May", "Jun.",
          "Jul.", "Aug.", "Sep.", "Oct.", "Nov.", "Dec."]

def datestr(s, lang):
    if not s:
        return ""
    p = s.split("-")
    y = p[0]
    m = int(p[1]) if len(p) > 1 else 0
    if lang == "ko":
        return f"{y}.{m:02d}" if m else y
    return f"{MONTHS[m]} {y}" if m else y

def L(o, lang):
    return o.get(lang, "") if isinstance(o, dict) else (o or "")

def esc(s):
    return _html.escape(s or "")

def bold(s):
    """**텍스트** -> <strong>텍스트</strong> (HTML escape 후 처리)."""
    parts = _html.escape(s or "").split("**")
    return "".join(f"<strong>{p}</strong>" if i % 2 else p for i, p in enumerate(parts))

def authors_html(s):
    """저자 문자열을 bold 처리하고 끝 마침표를 제거(뒤에 '. '를 붙일 때 이중 마침표 방지)."""
    return re.sub(r"\.(\s*</strong>)?(\s*)$", r"\1\2", bold(s))

def links_html(it):
    lk = it.get("links", [])
    if not lk:
        return ""
    return " " + " ".join(
        f'<a href="{esc(l["url"])}">[{esc(l["label"])}]</a>' for l in lk)

LABELS = {
    "ko": {"interests": "연구 관심 분야", "education": "학력", "thesis": "학위논문",
           "journal": "학술지 논문", "first": "주저자", "co": "공동저자", "report": "연구보고서", "forth": "발표 예정 (채택)", "service": "학회·연구모임 활동",
           "present": "학술 발표", "award": "수상", "sch": "장학", "proj": "연구 프로젝트",
           "exp": "경력", "lang": "사용 언어", "skill": "연구 도구", "updated": "기준일"},
    "en": {"interests": "Research Interests", "education": "Education", "thesis": "Thesis",
           "journal": "Journal Articles", "first": "First Author", "co": "Co-Author", "report": "Research Report", "forth": "Forthcoming (Accepted)", "service": "Academic Service & Research Community",
           "present": "Conference Presentations", "award": "Awards & Honors", "sch": "Scholarships & Fellowships",
           "proj": "Research Projects", "exp": "Professional Experience", "lang": "Languages",
           "skill": "Skills & Tools", "updated": "As of"},
}

CSS = """
@page { size: A4; margin: 14mm 16mm 15mm 16mm; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Malgun Gothic","\\B9D1\\C740 \\ACE0\\B515","Segoe UI",sans-serif;
       font-size: 10pt; line-height: 1.48; color: #1b1b1b; }
header { border-bottom: 1.6pt solid #222; padding-bottom: 7pt; margin-bottom: 10pt; }
h1 { font-size: 19pt; font-weight: 700; margin: 0 0 2pt; letter-spacing: -0.01em; }
h1 .en { font-size: 11.5pt; font-weight: 500; color: #666; margin-left: 7px; }
.headline { font-size: 10pt; color: #333; margin: 0 0 3pt; }
.contact { font-size: 8.7pt; color: #555; margin: 0; }
h2 { font-size: 10.5pt; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em;
     border-bottom: 0.6pt solid #c2c2c2; padding-bottom: 2pt; margin: 12pt 0 5pt; break-after: avoid; }
h3 { font-size: 9.3pt; font-weight: 700; color: #555; margin: 6pt 0 3pt; break-after: avoid; }
.entry { margin-bottom: 5pt; break-inside: avoid; }
.entry-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }
.entry-title { font-weight: 700; }
.entry-sub { color: #444; font-size: 9.3pt; }
.entry-date { color: #6b6b6b; font-size: 8.7pt; white-space: nowrap; flex-shrink: 0; }
ol.pubs { margin: 0; padding-left: 18px; }
ol.pubs li { margin-bottom: 6.5pt; padding-left: 4px; line-height: 1.5; break-inside: avoid; }
ol.pubs li .p-title { font-weight: 600; }
ul.simple { margin: 0; padding-left: 15px; list-style: none; }
ul.simple li { margin-bottom: 3pt; break-inside: avoid; }
ul.simple li .entry-date { display: inline; }
.interests { margin: 0; }
em { font-style: italic; color: #333; }
a { color: #24506b; text-decoration: none; }
.note { color: #555; }
.foot { margin-top: 12pt; padding-top: 5pt; border-top: 0.5pt solid #ddd;
        font-size: 7.8pt; color: #888; }
"""

def build_html(lang):
    H = LABELS[lang]
    p = d["profile"]
    other = "en" if lang == "ko" else "ko"
    o = [f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
         f'<title>CV — {esc(L(p["name"], lang))}</title><style>{CSS}</style></head><body>']

    # ---- header ----
    o.append('<header>')
    o.append(f'<h1>{esc(L(p["name"], lang))} <span class="en">{esc(L(p["name"], other))}</span></h1>')
    o.append(f'<p class="headline">{esc(L(p["headline"], lang))}</p>')
    contact = [esc(L(p["affiliation"], lang)), esc(L(p["location"], lang)), esc(p["email"])]
    o.append(f'<p class="contact">{" · ".join(x for x in contact if x)}</p>')
    o.append('</header>')

    # ---- research interests ----
    ints = L(p["interests"], lang)
    if ints:
        o.append(f'<section><h2>{H["interests"]}</h2>'
                 f'<p class="interests">{" · ".join(esc(x) for x in ints)}</p></section>')

    # ---- education ----
    o.append(f'<section><h2>{H["education"]}</h2>')
    for e in d["education"]:
        o.append('<div class="entry"><div class="entry-head">'
                 f'<span class="entry-title">{esc(L(e["degree"], lang))}</span>'
                 f'<span class="entry-date">{esc(L(e["period"], lang))}</span></div>'
                 f'<div class="entry-sub">{esc(L(e["inst"], lang))}</div></div>')
    o.append('</section>')

    # ---- thesis ----
    if d.get("theses"):
        o.append(f'<section><h2>{H["thesis"]}</h2><ol class="pubs">')
        for t in d["theses"]:
            note = f' <span class="note">({esc(L(t["note"], lang))})</span>' if L(t["note"], lang) else ""
            o.append(f'<li><span class="p-title">{bold(L(t["title"], lang))}</span>. <em>{esc(L(t["degree"], lang))}</em>, '
                     f'{esc(L(t["venue"], lang))}. {datestr(t["date"], lang)}.{note}{links_html(t)}</li>')
        o.append('</ol></section>')

    # ---- journal articles ----
    o.append(f'<section><h2>{H["journal"]}</h2>')
    for role in ("first", "co"):
        items = sorted([a for a in d["journal_articles"] if a["role"] == role],
                       key=lambda x: x["date"], reverse=True)
        if not items:
            continue
        o.append(f'<h3>{H[role]}</h3><ol class="pubs">')
        for a in items:
            note = f' {esc(L(a["note"], lang))}' if L(a["note"], lang) else ""
            o.append(f'<li>{authors_html(L(a["authors"], lang))}. <span class="p-title">{bold(L(a["title"], lang))}</span>. '
                     f'<em>{esc(L(a["venue"], lang))}</em>. {datestr(a["date"], lang)}.{note}{links_html(a)}</li>')
        o.append('</ol>')
    o.append('</section>')

    # ---- reports · presentations ----
    groups = [("report", d["reports"], None), ("forth", d["forthcoming"], "present")]
    groups += [(r, [x for x in d["presentations"] if x["role"] == r], None) for r in ("first", "co")]
    for role, rows, opens in groups:
        if role == "report":
            o.append(f'<h2>{H["report"]}</h2>')
        if opens:
            o.append(f'</section><section><h2>{H[opens]}</h2>')
        items = sorted(rows, key=lambda x: x["date"], reverse=True)
        if not items:
            continue
        o.append(('' if role == "report" else f'<h3>{H[role]}</h3>') + '<ol class="pubs">')
        for a in items:
            note = f' {esc(L(a["note"], lang))}' if L(a["note"], lang) else ""
            o.append(f'<li>{authors_html(L(a["authors"], lang))}. <span class="p-title">{bold(L(a["title"], lang))}</span>. '
                     f'<em>{esc(L(a["venue"], lang))}</em>. {datestr(a["date"], lang)}.{note}{links_html(a)}</li>')
        o.append('</ol>')
    o.append('</section>')

    # ---- service ----
    o.append(f'<section><h2>{H["service"]}</h2>')
    for e in d["service"]:
        o.append('<div class="entry"><div class="entry-head">'
                 f'<span class="entry-title">{esc(L(e["role"], lang))}</span>'
                 f'<span class="entry-date">{esc(L(e["period"], lang))}</span></div>'
                 f'<div class="entry-sub">{esc(L(e["org"], lang))}</div></div>')
    o.append('</section>')

    # ---- awards ----
    o.append(f'<section><h2>{H["award"]}</h2><ul class="simple">')
    for a in d["awards"]:
        o.append(f'<li>{esc(L(a["title"], lang))} <span class="entry-date">({a["year"]})</span> — {esc(L(a["org"], lang))}</li>')
    o.append('</ul></section>')

    # ---- scholarships ----
    o.append(f'<section><h2>{H["sch"]}</h2><ul class="simple">')
    for s in d["scholarships"]:
        yrs = ", ".join(str(y) for y in s["years"])
        o.append(f'<li>{esc(L(s["title"], lang))} <span class="entry-date">({yrs})</span> — {esc(L(s["org"], lang))}</li>')
    o.append('</ul></section>')

    # ---- projects ---- (경력과 동일한 entry 틀: 제목+우측 기간 / 기관)
    o.append(f'<section><h2>{H["proj"]}</h2>')
    for pr in d["projects"]:
        o.append('<div class="entry"><div class="entry-head">'
                 f'<span class="entry-title">{esc(L(pr["title"], lang))}</span>'
                 f'<span class="entry-date">{esc(L(pr["period"], lang))}</span></div>'
                 f'<div class="entry-sub">{esc(L(pr["org"], lang))}</div></div>')
    o.append('</section>')

    # ---- experience ----
    o.append(f'<section><h2>{H["exp"]}</h2>')
    for e in d["experience"]:
        o.append('<div class="entry"><div class="entry-head">'
                 f'<span class="entry-title">{esc(L(e["role"], lang))}</span>'
                 f'<span class="entry-date">{esc(L(e["period"], lang))}</span></div>'
                 f'<div class="entry-sub">{esc(L(e["org"], lang))}</div></div>')
    o.append('</section>')

    # ---- languages ----
    o.append(f'<section><h2>{H["lang"]}</h2><p class="interests">'
             + " · ".join(esc(L(x, lang)) for x in d["languages"]) + '</p></section>')

    # ---- skills ----
    o.append(f'<section><h2>{H["skill"]}</h2><ul class="simple">')
    for s in d["skills"]:
        o.append(f'<li><strong>{esc(L(s["category"], lang))}:</strong> {esc(L(s["items"], lang))}</li>')
    o.append('</ul></section>')

    o.append(f'<p class="foot">{H["updated"]}: {esc(d["_meta"]["updated"])}</p>')
    o.append('</body></html>')
    return "".join(o)

def find_browser():
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    for name in ("chrome", "msedge"):
        w = shutil.which(name)
        if w:
            return w
    return None

def render_pdf(html_path, pdf_path, browser):
    profile = tempfile.mkdtemp(prefix="cvpdf_")
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
           f"--user-data-dir={profile}", "--no-pdf-header-footer",
           f"--print-to-pdf={pdf_path}", Path(html_path).as_uri()]
    try:
        subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return os.path.exists(pdf_path)

def pdf_page_count(path):
    try:
        data = open(path, "rb").read()
        n = len(re.findall(rb"/Type\s*/Page(?![s])", data))
        return n or "?"
    except Exception:
        return "?"

def main():
    browser = find_browser()
    if not browser:
        print("ERROR: Chrome/Edge를 찾지 못했습니다. 브라우저 설치 경로를 확인하세요.")
        sys.exit(1)
    print(f"renderer: {browser}\n")
    targets = [("ko", "cv_ko.html", "Park_Jeonghyeon_CV_ko.pdf"),
               ("en", "cv_en.html", "Park_Jeonghyeon_CV_en.pdf")]
    ok_all = True
    for lang, hname, pname in targets:
        hp = OUT / hname
        hp.write_text(build_html(lang), encoding="utf-8")
        pp = OUT / pname
        if pp.exists():
            pp.unlink()
        ok = render_pdf(hp, pp, browser)
        ok_all = ok_all and ok
        if ok:  # 홈페이지의 「CV (PDF)」 버튼이 여는 파일
            site = ROOT / "src" / "assets" / "cv"
            site.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pp, site / pname)
        sz = pp.stat().st_size if ok else 0
        pages = pdf_page_count(pp) if ok else "-"
        print(f"[{lang}] {'OK ' if ok else 'FAIL'}  {pname}  ({sz:,} B, ~{pages}p)")
    counts = (f"학위 {len(d['theses'])} · 학술지 {len(d['journal_articles'])} · "
              f"발표 {len(d['presentations'])} · 수상 {len(d['awards'])} · "
              f"장학 {len(d['scholarships'])} · 프로젝트 {len(d['projects'])} · "
              f"학력 {len(d['education'])} · 경력 {len(d['experience'])}")
    print(f"\ncounts: {counts}")
    sys.exit(0 if ok_all else 2)

if __name__ == "__main__":
    main()
