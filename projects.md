---
layout: page
title: Projects
permalink: /projects/
---
Selected work in design, research, and strategy.

{% assign sorted = site.projects | sort: "year" | reverse %}
<div class="cards">
{% for p in sorted %}
  <a href="{{ p.url | relative_url }}" class="card{% if p.featured %} featured{% endif %}">
    {% if p.cover %}<img src="{{ p.cover | relative_url }}" alt="" loading="lazy">{% endif %}
    <div class="card-body">
      <span class="card-meta">{{ p.year }}{% if p.status %} · {{ p.status }}{% endif %}</span>
      <strong>{{ p.title }}</strong>
      <span>{{ p.summary }}</span>
      {% if p.tags %}<small>{{ p.tags | join: " · " }}</small>{% endif %}
    </div>
  </a>
{% endfor %}
</div>
