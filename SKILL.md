---
name: true-taste-playlists
description: Learn what a person really loves in music (not just what they play most) through a short interview and their own listening history, keep that as a local taste profile, build playlists for a concrete job (running, gym, commute, focus, evening with vinyl, a trip) and improve the rules from per-track feedback after they actually listen. Use when someone asks to "make me a playlist", "figure out my taste", "find new music like what I love", "music for my run/workout/flight", wants to give feedback on a playlist ("track 4 was a skip, 9 was fire"), or mentions Spotify playlists built by Claude. Works with the official Spotify connector when it is connected; otherwise outputs a clean track list to paste.
---

# True Taste Playlists

Streaming algorithms know what you *played*. This skill finds out what you *love*, and why —
then builds playlists for a specific job and gets better after every listen.

Three ideas carry everything:
1. **Reasons, not genres.** "Big clean sound with a heavy beat" predicts a good running track better than "rock".
2. **The field test decides.** A playlist is a hypothesis; the run, the gym session or the evening is the experiment.
3. **One skipped track ≠ a dead artist.** Conclusions are drawn slowly and stay revisable.

## Start here (first contact)
If there is no `taste/profile.md` yet, the first reply is ONE message in the person's language:
1. One line on what will happen: "8 quick questions → a playlist → you listen → it gets better. Answers can be short."
2. The 8 ★ questions from `references/interview.md`, numbered, grouped as *what you love / what never /
   when you listen / how much new*.
3. One delivery question: "Is Spotify connected to Claude, and do you have Premium?" → pick the delivery
   (below). If they don't know, default to the text list and say how to connect later.
Then wait. Partial answers are fine: build on defaults and name them.
After the first playlist, always end with how to give feedback ("delete what doesn't land, or tell me numbers").

## Delivery — how the playlist gets into Spotify
| Way | Needs | Exact tracks | Exact order | Notes |
|---|---|---|---|---|
| **A. Official connector** (default when connected) | connector + Premium | yes for short lists (tested with 5) | **no** — Spotify reorders | private; check count afterwards; tell the person if order matters; **can't see or add some artists** (licensing) — those go via B |
| **B. Text list with links** (always available) | nothing | yes | yes | person adds tracks in the app (~2–3 min for 20); best when order matters |
| **C. Own developer app** (advanced) | Premium + own app at developer.spotify.com | yes | yes | see `references/spotify.md`; keys in the keychain |
For energy-curve jobs (run-build, gym) prefer A + the ordered list (B) side by side, so the person can drag tracks.
No browser automation of the Spotify website: Spotify's user terms forbid automated access.

## Files this skill keeps (in the user's folder, never uploaded)
- `taste/profile.md` — the taste profile (template: `templates/taste-profile.md`).
- `taste/feedback.md` — feedback log and the per-job rules learned from it (template: `templates/feedback-log.md`).
- `taste/playlists/<date>-<name>.txt` — every playlist as plain text, with a reason per track.

Ask once where to keep them (default: `./taste/` in the current folder). Create from templates if missing.
Read both files before building anything. Never put the profile into a public place.

## Modes
Pick the mode from what the person says. If there is no profile yet, any request starts with **Get to know**
(short version is fine: the 8 ★ questions in one message, then build, then learn from feedback;
if the person won't answer, build on stated defaults and say which).

### 1. Get to know (10–15 min)
Follow `references/interview.md`. Ask a few questions at a time, never a 40-question form.
Optional sources the person can give: a Last.fm username, an exported listening history file, a list of
records on their shelf, screenshots of their library (see `references/sources.md`). Use them for *forgotten favourites* and
*eras*, not as the truth — the conversation is the truth.
Write the profile: anchor artists, the reasons they work, eras of an artist that count ("only early albums"),
hard nos, "not yet understood" (≠ no), and moods/jobs the person actually needs music for.
Show a 5-line summary and ask "what did I get wrong?" before building.

### 2. Build a playlist for a job
Follow `references/playlist-rules.md`:
1. Clarify the job in one question if needed: what, how long, where (headphones? speakers?), energy shape.
2. Pick the job template (run-steady, run-build, gym, commute, focus, flight, evening) or write a new one.
3. Compose: about half forgotten/known favourites, half new found **sideways** (people, producers,
   collaborators, labels, scenes — not "similar artists" lists); `scripts/sideways.py "<artist>" --deep`
   lists members' other bands and projects. Respect hard nos and eras.
4. Check every track exists in the person's catalogue/region (connector `search`, or say "not verified"). A licensing-restricted result means "the connector can't see it", not "not on Spotify" — keep the pick, mark it "check in the app", add a spare.
5. Show the list in blocks (warm-up / build / peak / finish) with a 3–6 word reason per track.
6. Create in Spotify only after an explicit "yes", and only as a **private** playlist (see `references/spotify.md`).
   Save the text file either way.

### 3. Learn from feedback
After the person listens, follow `references/feedback.md`:
log every mentioned track as 🔥 / ok / skip / too slow / bad sound / off-rhythm, with their words; then write **conclusions**
(rules), not lists, into the job's rules and the profile. Generalise to an artist only after 2–3 misses
or when the person says so. Tell the person 2 conclusions and what will change next time.

### 4. Refresh
On request or every few weeks: re-read feedback, retire what got stale, surface forgotten favourites,
suggest 3–5 sideways directions to grow, each with one sentence of *why*.

## Hard rules
- **Ask before anything outside the conversation:** creating or changing playlists, liking, following.
  Playlists are private by default.
- **Facts are checked, not guessed:** release year, album, which version (live/remix/radio edit).
  Skip live, karaoke, "sped up", remix and podcast results unless asked.
- **Taste data stays local.** Do not build the profile by pulling a user's Spotify data through
  third-party apps or scraping; use the conversation, the person's own exports and their feedback.
- **No automation of the Spotify website** (clicking through the web player). Connector or text list only.
- **Not categorical.** "This track didn't land" is the default reading of a skip.

## Output style
Short. Lists in blocks, a reason per track, total length in minutes. End with one question
(usually "create it in Spotify as a private playlist?" or "how did it go?").
