---
layout: page
title: A Portfolio
permalink: /projects/
---
## How I Do What I Do

- I am ferociously dedicated to the application and appreciation of human-centric design and design thinking as a practice.
- I am able to view a project holistically, taking into account not only design but the need for thorough discovery and healthy engagement with delivery. 
- I am devoted to clarity and understanding as a key foundation of experience and product design.
- I believe that nobody does this kind of work alone, we only succeed if we're in it together: business, design, product, and engineering.
- I am adept at interrogating and mapping complicated processes, accounting for variations and perspectives.
- I am forever interested in the viewpoints and experiences of others.
- I am skilled at knowing when a design or discovery effort can be trusted (in whole or in part) to AI, and when it needs to be handled directly through hands-on work.
- I am drawn towards mentorship as an integral part of a senior designer's role.

## My Résumé

{% include pdf.html src="/assets/pdf/ThomasLStrickland_Resume_12092026b.pdf" %}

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
