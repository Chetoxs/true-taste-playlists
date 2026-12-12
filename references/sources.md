# Where taste and discovery data come from

The profile is built from the person (conversation + feedback) and from sources they own.
Spotify is used to *find and deliver* tracks, not as the basis of the profile (see `spotify.md`).

## Sideways discovery — `scripts/sideways.py` (MusicBrainz, free, no key)
```
python3 scripts/sideways.py "Pendulum" --deep
```
Shows an artist's members, collaborations and side projects; `--deep` follows each member to their
other bands (Pendulum → Rob Swire, Gareth McGrillen → Knife Party). Each lead becomes a "via" line.
Standard library only; ~1 request/second (MusicBrainz rule). Leads are names — verify tracks in the catalogue.
Also worth checking by hand on musicbrainz.org or Discogs: producers and engineers of a loved album
("produced by" credits), the label's roster in the same years.

## The person's own history (optional, ask first)
| Source | What it gives | Access |
|---|---|---|
| Last.fm | top artists/tracks by period, scrobbles back to the 2000s → *forgotten favourites* and *eras*; `artist.getSimilar`, tags | public profile pages need nothing; the API needs the person's own free API key (non-commercial use) |
| ListenBrainz | open listening history, similar artists | public profile; API token for private actions |
| Spotify "Download your data" | streaming history file the person requests in their account privacy settings | the person gives the file |
| Shelf / receipts / tickets | what they paid for — the strongest signal | photo or list |

Rules:
- Ask before reading any account; never ask for passwords. API keys stay in the person's keychain or
  environment, never in files or chat.
- History older than ~5 years = eras and forgotten favourites, not current taste.
- Use history to ask better questions ("You played X 400 times in 2012 — still love them?"), not to decide.

## Spotify connector as a light signal
With the person's permission, `search` for "my recently played" or "my playlists" can confirm what's in
rotation right now. Use it in the moment (e.g. not to repeat last week's tracks); don't copy it into the
long-term profile.
