---
layout: page
title: Sketches of Ghosts
permalink: /sketches/
---
## Who are these ghosts?

In October 2024, I took on the minor challenge of doing a daily sketch for [Inktober](https://inktober.com). The first was what I called a "Concerned Ghost," and I stuck with the theme as the month went on.

{% assign files = site.static_files | where_exp: "f", "f.path contains '/assets/sketches/'" | sort: "path" | reverse %}
<div class="gallery">
{% for f in files %}
  {% assign ext = f.extname | downcase %}
  {% if ext == ".jpg" or ext == ".jpeg" or ext == ".png" or ext == ".webp" %}
  {% assign cap = f.basename | slice: 11, 100 | replace: "-", " " %}
  <a href="{{ f.path | relative_url }}" data-caption="{{ cap }}"><img src="{{ f.path | relative_url }}" alt="{{ cap }}" loading="lazy"></a>
  {% endif %}
{% endfor %}
</div>
<div id="lightbox" hidden><img alt=""><p></p></div>
<script>
const lb = document.getElementById("lightbox");
document.querySelectorAll(".gallery a").forEach(a => a.addEventListener("click", e => {
  e.preventDefault();
  lb.querySelector("img").src = a.href;
  lb.querySelector("p").textContent = a.dataset.caption;
  lb.hidden = false;
}));
lb.addEventListener("click", () => lb.hidden = true);
</script>
