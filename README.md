# True Taste Playlists — a Claude skill

**Streaming algorithms know what you played. This skill finds out what you love — and why —
then builds playlists for a real job (a run, the gym, a flight) and gets better after every listen.**

## What makes it different
- **Reasons, not genres.** It learns *why* things land for you ("big clean sound, heavy beat") — that predicts the next hit.
- **Built for a job.** Length, energy shape (build / flat / calm), headphones or speakers, your pace.
- **Sideways discovery.** New music found through people — producers, features, side projects, labels, scenes —
  with a one-line *why* for every new track. A bundled script walks MusicBrainz: Pendulum → Rob Swire → Knife Party.
- **Pace-aware.** For runs it uses the BPM Spotify returns to stay near your cadence.
- **The field test decides.** After the run, say "4 was a skip, 9 was fire" (or just delete what didn't land).
  The skill turns that into rules for next time.
- **Not categorical.** One skipped track is about that track, not the artist.
- **Your profile stays on your computer** as two Markdown files you can read and edit.

## Start here
1. Install the skill (below). Optional: connect Spotify in Claude (Settings → Connectors → Spotify).
2. Say: **"Make me a playlist for my run"** (or gym, commute, flight, an evening with records).
3. Answer 8 short questions in one message — a few words each is enough (~5 minutes).
4. Check the list, say "create it" — or add the tracks yourself from the links.
5. Listen. Delete what doesn't land, or tell Claude "3 was fire, 7 skip". The next one is better.

## How it works
1. **Get to know** — 8 short questions in one message (or a longer chat if you enjoy it). Optional: Last.fm, your own exports, a photo of your record shelf.
2. **Build** — a playlist for the job, in blocks, each track with a reason.
3. **Create** — in Spotify as a *private* playlist through the official Spotify connector for Claude, only after you say yes. No connector? You get a clean text list.
4. **Learn** — your feedback becomes dated rules (marked *hypothesis* until confirmed).

See a full simulated loop in [`examples/lena-steady-run.md`](examples/lena-steady-run.md).

## Install
**Claude Code:** copy the folder to `~/.claude/skills/true-taste-playlists/` (or `.claude/skills/` in a project).
**Claude apps:** zip the folder and upload it as a custom skill in Claude's settings.
Then say: *"Make me a playlist for my run"* or *"Figure out my music taste."*

Optional: connect Spotify in Claude (Settings → Connectors → Spotify) so the skill can search the catalogue and create playlists.

## What it deliberately doesn't do
- It doesn't pull your Spotify data through third-party apps to build a profile (Spotify's developer policy restricts that), and it doesn't click through the Spotify website.
- It never likes, follows or publishes anything without asking. Playlists are private by default.

## Files
```
SKILL.md                      the skill
references/interview.md       questions
references/playlist-rules.md  rules and job templates
references/feedback.md        turning feedback into rules
references/spotify.md         connector flow and fallback
templates/                    profile and feedback log
examples/                     a simulated full loop
```

## Status
Early version. Tested on simulated listeners; Spotify connector tested on one account (search, history, creating a playlist — Spotify kept the tracks but reordered them). Known limit: the connector hides some artists for licensing reasons even when they are on Spotify in your region — the skill marks those "check in the app" instead of replacing them.

## License
MIT — see [LICENSE](LICENSE).
