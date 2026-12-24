---
pageTitle: "Publications"
pageDescription: "Journal articles, conference presentations, awards, and scholarships of Park Jeonghyeon."
---

<div class="page-intro">
  <p class="eyebrow">Publications</p>
  <h1>Publications</h1>
  <p>This page brings together journal articles, conference presentations, awards, and scholarships, covering both first-author work and collaborative research.</p>
</div>

## Theses

{% for t in cv.theses -%}
<div class="pub-item">
  <div class="pub-title">{{ t.title[lang] }}</div>
  <div class="pub-meta">{{ t.authors[lang] | mdBold | rtrimDot | safe }}. {{ t.degree[lang] }}, {{ t.venue[lang] }}. {{ t.date | cvDate(lang) }}.{% if t.note[lang] %} <em>({{ t.note[lang] }})</em>{% endif %}</div>
  {% if t.takeaway[lang] %}<div class="pub-takeaway">{{ t.takeaway[lang] }}</div>{% endif %}
  {% if t.links | length %}<div class="pub-links">{% for l in t.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## Journal Articles

### First Author

{% for a in cv.journal_articles | byRole("first") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### Co-Author

{% for a in cv.journal_articles | byRole("co") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## Research Report

{% for a in cv.reports | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ a.title[lang] }}</div>
  <div class="pub-meta">{{ a.authors[lang] | mdBold | rtrimDot | safe }}. {{ a.venue[lang] }}. {{ a.date | cvDate(lang) }}.{% if a.note[lang] %} {{ a.note[lang] }}{% endif %}</div>
  {% if a.takeaway[lang] %}<div class="pub-takeaway">{{ a.takeaway[lang] }}</div>{% endif %}
  {% if a.links | length %}<div class="pub-links">{% for l in a.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## Conference Presentations

### Forthcoming (Accepted)

{% for p in cv.forthcoming | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### First Author

{% for p in cv.presentations | byRole("first") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

### Co-Author

{% for p in cv.presentations | byRole("co") | sortByDateDesc -%}
<div class="pub-item">
  <div class="pub-title">{{ p.title[lang] }}</div>
  <div class="pub-meta">{{ p.authors[lang] | mdBold | rtrimDot | safe }}. {{ p.venue[lang] }}. {{ p.date | cvDate(lang) }}.{% if p.note[lang] %} <em>{{ p.note[lang] }}</em>{% endif %}</div>
  {% if p.links | length %}<div class="pub-links">{% for l in p.links %}<a class="pub-link" href="{{ l.url }}">{{ l.label }}</a> {% endfor %}</div>{% endif %}
</div>
{% endfor %}

---

## Academic Service & Research Community

<ul class="cv-list">
{% for s in cv.service -%}
  <li><strong>{{ s.role[lang] }}</strong> ({{ s.period[lang] }}) — {{ s.org[lang] }}</li>
{% endfor -%}
</ul>

---

## Scholarships & Awards

### Awards

<ul class="cv-list">
{% for a in cv.awards -%}
  <li><strong>{{ a.title[lang] }}</strong> ({{ a.year }}) — {{ a.org[lang] }}</li>
{% endfor -%}
</ul>

### Scholarships

<ul class="cv-list">
{% for s in cv.scholarships -%}
  <li><strong>{{ s.title[lang] }}</strong> ({{ s.years | join(", ") }}) — {{ s.org[lang] }}</li>
{% endfor -%}
</ul>
