---
pageTitle: "프로젝트"
pageDescription: "박정현이 참여한 주요 연구 프로젝트 목록입니다."
---

<div class="page-intro">
  <p class="eyebrow">Projects</p>
  <h1>연구 프로젝트</h1>
  <p>에너지 전환, 기후 담론, 남북 환경 협력, 환경대학원 역사 연구 등 다양한 주제의 프로젝트에 참여해 왔습니다.</p>
</div>

{% for p in cv.projects -%}
<div class="proj-item">
  <div class="proj-title">{{ p.title[lang] }}</div>
  <div class="proj-meta">{{ p.period[lang] }} | {{ p.org[lang] }}</div>
  {% if p.desc[lang] %}<div class="proj-desc">{{ p.desc[lang] }}</div>{% endif %}
</div>
{% endfor %}
