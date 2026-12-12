#!/usr/bin/env python3
"""Sideways discovery: people around an artist, from MusicBrainz (free, no key).

Usage:  python3 sideways.py "Pendulum" [--deep] [--json]

--deep  also look at each member's other bands and projects (e.g. Pendulum -> Rob Swire
        -> Knife Party). Slower: about 1 second per member.

Prints band members, member-of bands, collaborations, side projects and other
artist-to-artist relationships. Use the names as leads, then verify tracks in the
catalogue. MusicBrainz asks for <= 1 request/second and a descriptive User-Agent.
Standard library only; sends nothing but the artist name to musicbrainz.org.
"""
import json
import sys
import time
import urllib.parse
import urllib.error
import urllib.request

API = "https://musicbrainz.org/ws/2"
UA = "true-taste-playlists/0.1 (open-source Claude skill; https://github.com/Chetoxs/true-taste-playlists)"


NAMES = {
    ("member of band", True): "members",
    ("member of band", False): "member of",
    ("collaboration", True): "collaborators (they joined)",
    ("collaboration", False): "collaborations / side projects",
    ("is person", False): "same person as",
    ("is person", True): "also performs as",
    ("instrumental supporting musician", True): "touring / session players",
    ("vocal supporting musician", True): "backing vocalists",
    ("subgroup", False): "subgroup of",
    ("subgroup", True): "subgroups",
    ("teacher", True): "teachers",
    ("tribute", True): "tributes",
}


def get(path, params):
    url = f"{API}/{path}?{urllib.parse.urlencode({**params, 'fmt': 'json'})}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.load(r)
            time.sleep(1.1)  # MusicBrainz rate limit
            return data
        except urllib.error.HTTPError as e:
            if e.code != 503 or attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))  # busy / rate-limited: back off and retry


def find_artist(name):
    res = get("artist", {"query": f'artist:"{name}"', "limit": 5})
    artists = res.get("artists", [])
    if not artists:
        return None
    exact = [a for a in artists if a.get("name", "").lower() == name.lower()]
    return (exact or artists)[0]


def relations(mbid):
    data = get(f"artist/{mbid}", {"inc": "artist-rels"})
    out, ids = {}, {}
    for rel in data.get("relations", []):
        other = rel.get("artist") or {}
        if not other.get("name"):
            continue
        kind = rel.get("type", "related")
        backward = rel.get("direction") == "backward"
        label = NAMES.get((kind, backward), f"{kind} ({'they → this artist' if backward else 'this artist → them'})")
        years = "-".join(x for x in (rel.get("begin") or "", rel.get("end") or "") if x)
        out.setdefault(label, []).append(other["name"] + (f" [{years}]" if years else ""))
        ids.setdefault(label, []).append((other["name"], other.get("id")))
    return data.get("name"), data.get("disambiguation", ""), out, ids


def deep(name, ids, limit=10):
    """Other bands / projects of this artist's members."""
    found = {}
    people = (ids.get("members", []) + ids.get("collaborators (they joined)", []))[:limit]
    for person, pid in people:
        if not pid:
            continue
        _, _, rels, _ = relations(pid)
        for label in ("member of", "collaborations / side projects", "also performs as", "same person as"):
            for other in rels.get(label, []):
                if not other.startswith(name):
                    found.setdefault(person, set()).add(other)
    return found


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    artist = find_artist(" ".join(args))
    if not artist:
        print("Not found on MusicBrainz.")
        sys.exit(2)
    name, disamb, rels, ids = relations(artist["id"])
    via = deep(name, ids) if "--deep" in sys.argv else {}
    if "--json" in sys.argv:
        print(json.dumps({"artist": name, "mbid": artist["id"], "relations": rels,
                          "members_elsewhere": {k: sorted(v) for k, v in via.items()}},
                         ensure_ascii=False, indent=1))
        return
    print(f"{name}{' — ' + disamb if disamb else ''}  (musicbrainz.org/artist/{artist['id']})")
    if not rels:
        print("  no artist relationships recorded")
    for label, names in sorted(rels.items()):
        print(f"  {label}: {', '.join(sorted(set(names)))}")
    if via:
        print("  members elsewhere (sideways leads):")
        for person, others in sorted(via.items()):
            print(f"    {person} -> {', '.join(sorted(others))}")


if __name__ == "__main__":
    main()
