import json, os
from itertools import islice

try:
    from psnawp_api import PSNAWP

    client = PSNAWP(os.environ["NPSSO"]).me()
    games = []
    for t in islice(client.title_stats(), 8):
        played = getattr(t, "last_played_date_time", None)
        dur = getattr(t, "play_duration", None)
        games.append({
            "name": t.name,
            "image": getattr(t, "image_url", "") or "",
            "played": played.isoformat() if played else None,
            "hours": round(dur.total_seconds() / 3600, 1) if dur else None,
        })
    games.sort(key=lambda g: g["played"] or "", reverse=True)
    with open("_data/playstation.json", "w") as f:
        json.dump(games, f, indent=1)
except Exception as e:
    print("PlayStation fetch failed:", e)
