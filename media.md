---
layout: page
title: Too Many Movie
permalink: /media/
---

{% if site.data.playstation.size > 0 %}
## Playing
<div class="tiles games">
{% for g in site.data.playstation limit:8 %}
  <div class="tile">
    {% if g.image != "" %}<img src="{{ g.image }}" alt="{{ g.name }}" loading="lazy">{% endif %}
    <span class="tile-title">{{ g.name }}</span>
    {% if g.hours %}<small>{{ g.hours }} hrs</small>{% endif %}
    <small>{{ g.played | date: "%b %-d, %Y" }}</small>
  </div>
{% endfor %}
</div>
{% endif %}

{% if site.data.lastfm_recent.size > 0 %}
## Listening
{% assign latest = site.data.lastfm_recent.first %}
{% if latest.blurb and latest.blurb != "" %}
<blockquote>{{ latest.blurb }}<br><small>{{ latest.artist }} · <a href="https://www.last.fm/music/{{ latest.artist | url_encode }}">via Last.fm</a></small></blockquote>
{% endif %}
<div class="tiles tracks">
{% for t in site.data.lastfm_recent limit:8 %}
  <a href="{{ t.url }}" class="tile">
    {% if t.art != "" %}<img src="{{ t.art }}" alt="{{ t.album }} cover" loading="lazy">{% else %}<span class="noart"></span>{% endif %}
    <span class="tile-title">{{ t.name }}</span>
    <small>{{ t.artist }}</small>
    <small>{% if t.now_playing %}Now playing{% else %}{{ t.played | date: "%b %-d" }}{% endif %}</small>
  </a>
{% endfor %}
</div>
<p class="more"><a href="https://www.last.fm/user/{{ site.lastfm_username }}">More on Last.fm →</a></p>
{% endif %}

## Movies, Now More Than Ever!
{% assign newest = site.data.letterboxd.first %}
{% if newest.quote and newest.quote != "" %}
<blockquote>“{{ newest.quote }}”<br><small>{{ newest.title }} · <a href="{{ newest.quote_url }}">via Wikiquote</a></small></blockquote>
{% endif %}
<div class="tiles films">
{% for f in site.data.letterboxd limit:8 %}
  <a href="{{ f.link }}" class="tile">
    {% if f.poster != "" %}<img src="{{ f.poster }}" alt="{{ f.title }} poster" loading="lazy">{% endif %}
    <span class="tile-title">{{ f.title }} ({{ f.year }})</span>
    {% if f.stars and f.stars != "" %}<small class="stars">{{ f.stars }}</small>{% endif %}
    <small>{{ f.watched | date: "%b %-d, %Y" }}</small>
  </a>
{% endfor %}
</div>
<p class="more"><a href="https://letterboxd.com/{{ site.letterboxd_username }}/">More on Letterboxd →</a></p>

{% if site.data.storygraph.size > 0 %}
## Reading
{% assign current = site.data.storygraph | where: "Read Status", "currently-reading" %}
{% assign done = site.data.storygraph | where: "Read Status", "read" | sort: "Last Date Read" | reverse %}
<div class="tiles books">
{% for b in current %}
  <div class="tile">
    <img src="https://covers.openlibrary.org/b/isbn/{{ b['ISBN/UID'] }}-M.jpg?default=false" alt="" loading="lazy" onerror="this.style.display='none'">
    <span class="tile-title">{{ b['Title'] }}</span>
    <small>{{ b['Authors'] }}</small>
    <small>Reading now</small>
  </div>
{% endfor %}
{% for b in done limit:8 %}
  <div class="tile">
    <img src="https://covers.openlibrary.org/b/isbn/{{ b['ISBN/UID'] }}-M.jpg?default=false" alt="" loading="lazy" onerror="this.style.display='none'">
    <span class="tile-title">{{ b['Title'] }}</span>
    <small>{{ b['Authors'] }}</small>
    <small>{{ b['Last Date Read'] | date: "%b %-d, %Y" }}</small>
  </div>
{% endfor %}
</div>
{% if site.storygraph_username != "" %}<p class="more"><a href="https://app.thestorygraph.com/profile/{{ site.storygraph_username }}">More on StoryGraph →</a></p>{% endif %}
{% endif %}
