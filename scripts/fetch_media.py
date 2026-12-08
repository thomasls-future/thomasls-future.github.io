import json, os, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone

LFM_USER = "thomas_1972"
LB_USER = "thomasls"

# Last.fm's generic "no art" placeholder
LFM_PLACEHOLDER = "2a96cbd8b46e442fc41c2b86b821562f"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "media-sync"})
    return urllib.request.urlopen(req, timeout=30).read()


def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=1)


def stars(r):
    if not r:
        return ""
    r = float(r)
    return "★" * int(r) + ("½" if r % 1 else "")


def clean(s):
    s = re.sub(r"<ref.*?</ref>|<[^>]+>", "", s)
    s = re.sub(r"\{\{.*?\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    return s.replace("'''", "").replace("''", "").strip()


def artist_blurb(artist):
    try:
        d = json.loads(get(
            "https://ws.audioscrobbler.com/2.0/?method=artist.getinfo&autocorrect=1"
            f"&artist={urllib.parse.quote(artist)}&api_key={os.environ['LASTFM_KEY']}&format=json"))
        bio = re.sub(r"<a .*?</a>", "", d["artist"]["bio"]["summary"])
        bio = re.sub(r"<[^>]+>", "", bio).strip()
        return re.split(r"(?<=[.!?])\s", bio)[0][:240]
    except Exception:
        return ""


def film_quote(title, year):
    for page in (f"{title} ({year} film)", f"{title} (film)", title):
        try:
            d = json.loads(get(
                "https://en.wikiquote.org/w/api.php?action=parse&prop=wikitext"
                f"&redirects=1&format=json&page={urllib.parse.quote(page)}"))
            text = d["parse"]["wikitext"]["*"]
            url = "https://en.wikiquote.org/wiki/" + urllib.parse.quote(d["parse"]["title"].replace(" ", "_"))
        except Exception:
            continue
        for line in text.split("\n"):
            if re.match(r"==\s*(See also|External links|Cast|Taglines)", line):
                break
            if line.startswith("* "):
                q = clean(line[2:])
                if 25 <= len(q) <= 220:
                    return q, url
    return "", ""


# --- Last.fm ---
try:
    lfm = json.loads(get(
        "https://ws.audioscrobbler.com/2.0/?method=user.getrecenttracks"
        f"&user={LFM_USER}&api_key={os.environ['LASTFM_KEY']}&format=json&limit=20"))
    tracks = []
    for t in lfm["recenttracks"]["track"]:
        imgs = {i["size"]: i["#text"] for i in t.get("image", [])}
        art = imgs.get("extralarge") or imgs.get("large") or ""
        if LFM_PLACEHOLDER in art:
            art = ""
        uts = (t.get("date") or {}).get("uts")
        tracks.append({
            "artist": t["artist"]["#text"],
            "name": t["name"],
            "album": t["album"]["#text"],
            "art": art,
            "url": t["url"],
            "now_playing": t.get("@attr", {}).get("nowplaying") == "true",
            "played": datetime.fromtimestamp(int(uts), timezone.utc).isoformat() if uts else None,
        })
    if tracks:
        tracks[0]["blurb"] = artist_blurb(tracks[0]["artist"])
    save("_data/lastfm_recent.json", tracks)
except Exception as e:
    print("Last.fm fetch failed:", e)

# --- Letterboxd ---
try:
    ns = {"lb": "https://letterboxd.com"}
    root = ET.fromstring(get(f"https://letterboxd.com/{LB_USER}/rss/"))
    films = []
    for i in root.iter("item"):
        if i.find("lb:filmTitle", ns) is None:
            continue
        m = re.search(r'<img src="([^"]+)"', i.findtext("description") or "")
        films.append({
            "title": i.findtext("lb:filmTitle", namespaces=ns),
            "year": i.findtext("lb:filmYear", namespaces=ns),
            "rating": i.findtext("lb:memberRating", namespaces=ns),
            "stars": stars(i.findtext("lb:memberRating", namespaces=ns)),
            "watched": i.findtext("lb:watchedDate", namespaces=ns),
            "rewatch": i.findtext("lb:rewatch", namespaces=ns) == "Yes",
            "poster": m.group(1) if m else "",
            "link": i.findtext("link"),
        })
    # Newest watched date first (not newest logged)
    films.sort(key=lambda f: f["watched"] or "", reverse=True)
    if films:
        films[0]["quote"], films[0]["quote_url"] = film_quote(films[0]["title"], films[0]["year"])
    save("_data/letterboxd.json", films)
except Exception as e:
    print("Letterboxd fetch failed:", e)
