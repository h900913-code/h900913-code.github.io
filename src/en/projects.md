---
pageTitle: "Projects"
pageDescription: "Selected research projects involving Park Jeonghyeon."
---

<div class="page-intro">
  <p class="eyebrow">Projects</p>
  <h1>Research Projects</h1>
  <p>His project work spans energy transition, climate discourse, inter-Korean environmental cooperation, and institutional research on environmental education.</p>
</div>

{% for p in cv.projects -%}
<div class="proj-item">
  <div class="proj-title">{{ p.title[lang] }}</div>
  <div class="proj-meta">{{ p.period[lang] }} | {{ p.org[lang] }}</div>
  {% if p.desc[lang] %}<div class="proj-desc">{{ p.desc[lang] }}</div>{% endif %}
</div>
{% endfor %}
