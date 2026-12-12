# Building a playlist for a job

## Universal rules
1. **Length fits the job** (a 60-min run gets 60–75 min, not "about an hour of random").
2. **Energy shape is designed**, not accidental: warm-up → build → peak → finish (or flat, or calming).
3. **Half known / half new** — by default; use the person's own share if given. Drop new to ~30 % when the
   catalogue can't be checked or the person wants something safe now. Never pad with filler you're unsure of.
4. **Sideways discovery:** follow people, not genres — producers, features, members' side projects,
   labels, the scene and city, who the artist names as influence, who they toured with.
   Each new track gets a one-line "via" ("Knife Party — two members of Pendulum").
   Tool: `scripts/sideways.py "<artist>" --deep` (members, side projects, collaborations) — see `references/sources.md`.
   Spotify `search` can also return "similar" — use it as a last resort; it gives "similar", we want "sideways".
   Language-learning picks are allowed too, labelled as such ("Spanish — you're learning it").
5. **No repeats over a third** of the previous playlist for the same job. Proven 🔥 tracks are a compass, not a loop.
6. **Respect eras and nos** from the profile. "Not yet understood" artists: at most 1 track, and say so —
   never in run or gym jobs (a miss there costs the session); evening and commute are the place to try.
7. **Anthems in moderation:** 1–2 per playlist. Anthem = a song built as a motivational chant
   (title-as-slogan chorus, "you can do it" lyrics), not just any loud track.
8. **Verify every track** in the person's region before showing (connector `search`: status PLAYABLE).
   Prefer the original studio version. For running jobs note the BPM `search` returns and keep it near the
   person's cadence (or a clean half/double of it).
   Unsure the title exists or is spelled right → mark `(?)` and verify, or replace it.
9. **Sound quality:** if the person is sensitive to it, avoid raw/lo-fi/live-room productions for headphone jobs.
10. **Era edges:** a track from the boundary album of a liked era counts as "not yet understood", not as safe.

## Job templates (starting points — the profile and feedback override them)
The person's own numbers win (length, pace). The "heuristics" column is a default for someone with no
profile yet; a melodic listener gets a melodic run playlist, just with a steady beat.
| Job | Length | Shape | Starting heuristics |
|---|---|---|---|
| run-build (one hard run) | 70–95 min | energy only grows, angriest at the end, no cool-down | heavy big beat, clean wide production; melodic favourites rarely work |
| run-steady (easy runs) | 45–75 min | flat, no spikes | the profile's sound world with a steady beat; match cadence |
| gym / strength | 60–90 min | heavy and groovy, tempo below running | riffs, half-time beats; avoid long intros |
| commute / walk | 45–90 min | lively, varied | mix genres, hooks, rap-rock, indie |
| focus | 60–120 min | flat, low distraction | instrumental or foreign-language vocals, no sudden drops |
| flight / long trip | 3–7 h | calm, long arcs | albums whole or in long runs, download in advance |
| evening / vinyl mood | 60–100 min | slow arc | era- or label-themed, good for discovering records to buy |

## Showing the playlist
Blocks with headers, each line: `Artist — Title | reason | mm:ss`. Total minutes at the top.
Mark anything not verified in the catalogue. Ask before creating it in Spotify.

## Saving
Write `taste/playlists/<YYYY-MM-DD>-<slug>.txt` with a header: job, rules used, date, link (after creation).
