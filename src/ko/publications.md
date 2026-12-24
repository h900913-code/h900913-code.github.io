---
pageTitle: "연구성과"
pageDescription: "박정현의 학술지 논문, 학회 발표, 수상 및 장학 내역입니다."
---

<div class="page-intro">
  <p class="eyebrow">Publications</p>
  <h1>연구성과</h1>
  <p>학술지 논문, 학회 발표, 수상 및 장학 내역을 한곳에 정리했습니다. 주저자 연구와 공동 연구를 함께 볼 수 있습니다.</p>
</div>

## 학위논문

{% for t in cv.theses -%}
<div class="pub-item">
  <div class="pub-title">{{ t.title[lang] }}</div>
  <div class="pub-meta">{{ t.authors[lang] | mdBold | rtrimDot | safe }}. {{ t.degree[lang] }}, {{ t.venue[lang] }}. {{ t.date | cvDate(lang) }}.{% if t.note[lang] %} <em>({{ t.note[lang] }})</em>{% endif %}</div>
  {% if t.takeaway[lang] %}<div class="pub-takeaway">{{ t.takeaway[lang] }}</div>{% endif %}
  {% if t.links | length %}<div class="pub-links">{% for l in t.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## 학술지 논문

### 주저자

{% for a in cv.journal_articles | byRole("first") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### 공동저자

{% for a in cv.journal_articles | byRole("co") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## 연구보고서

{% for a in cv.reports | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## 학회 발표

### 발표 예정 (채택)

{% for p in cv.forthcoming | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### 주저자

{% for p in cv.presentations | byRole("first") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### 공동저자

{% for p in cv.presentations | byRole("co") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## 학회·연구모임 활동

<ul class="cv-list">
{% for s in cv.service -%}
  <li><strong>{{ s.role[lang] }}</strong> ({{ s.period[lang] }}) — {{ s.org[lang] }}</li>
{% endfor -%}
</ul>

---

## 수상 및 장학

### 수상

<ul class="cv-list">
{% for a in cv.awards -%}
  <li><strong>{{ a.title[lang] }}</strong> ({{ a.year }}) — {{ a.org[lang] }}</li>
{% endfor -%}
</ul>

### 장학

<ul class="cv-list">
{% for s in cv.scholarships -%}
  <li><strong>{{ s.title[lang] }}</strong> ({{ s.years | join(", ") }}) — {{ s.org[lang] }}</li>
{% endfor -%}
</ul>
