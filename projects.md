---
layout: page
title: A Portfolio
permalink: /projects/
---
The heart of experience strategy and design is storytelling, and those stories need a storyteller. (Like me, for instance.)

A stack of wireframes or an archived presentation, they say “This Was Done,” but they don’t always communicate why or how or where things went wrong before they went right.

Take a look, check out the details, then ask me some questions.

## My Résumé

[This is me on paper.]({{ "/assets/pdf/ThomasLStrickland_Resume_12092026b.pdf" | relative_url }}) 

## My Work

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
