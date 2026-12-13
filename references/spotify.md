# Spotify: checking tracks and creating playlists

## Preferred: the official Spotify connector for Claude
The person connects it once in Claude (Settings → Connectors → Spotify) **and signs in with their Spotify account**.
The tool set changes between versions — check which tools you actually have:
- seen 2026-12-05: `search`, `generate_playlist`, `save_to_library`, `remove_from_library`, `get_currently_playing`;
- listed on claude.com/connectors/spotify the same day: `create_playlist`, `fetch_tracks`, `add_to_library`, ….
If `create_playlist` accepts tracks, prefer it over `generate_playlist`; if `fetch_tracks` exists, use it to read
a playlist back and to diff it against the saved text file (deleted tracks = skips).
Spotify also announced device switching (Spotify Connect) from the chat; there is no documented queue/skip tool.

What each is good for:
- `search` — find a track by "Artist - Title". Returns the track URI, album, duration, `playback.status`
  (PLAYABLE = available in the person's region; unlicensed results are filtered out) and often **BPM** —
  useful for matching running cadence. Works for catalogue lookups even before sign-in; personal queries
  (history, library, own playlists) need the person signed in.
  **Caution — the connector does not see the whole catalogue** (test 2026-12-13, ~120 tracks, one account):
  whole artists came back as `LICENSOR_RESTRICTED` / "results removed because of licensing restrictions"
  (e.g. Eminem, Kanye West, Ado, Limp Bizkit, Rammstein, Pop Smoke, Lil Wayne, Poppy, Bad Omens), while the same
  tracks were in the person's region and played fine in the Spotify app — one of them the person even follows.
  35 of 36 such tracks were then found in the app. So a restricted/filtered result means
  **"not visible to the connector"**, not "not on Spotify".
- `generate_playlist` — Spotify builds a **private** playlist from a natural-language request.
  Needs **Spotify Premium**. It does not take a list of track URIs: Spotify chooses the tracks.
  Write the prompt in the person's language, starting with "Create…", ≤ 1000 characters.
  The result is an "AI playlist" owned by Spotify in the person's library; the web player may not open it.
  **Test 2026-12-05:** asked for exactly 5 named tracks in order → it used exactly those 5 tracks, no extras,
  but **reordered them** (1-2-3-4 became 3-2-4-1). So: exact *set* works for short lists, *order* does not.
  For jobs where order matters (energy curve), tell the person, or keep the order in the text file and
  let them drag the tracks. Longer lists: untested — check the count afterwards.
  Its contents show in the chat's playlist card (widget state), not through a tool call.
- Reading what's inside a playlist is not available — for feedback, ask the person (or compare from the app).
- `save_to_library` / `remove_from_library` — like/unlike a track, follow an artist, save a playlist.
  Only on explicit request.

### Flow
1. **Verify**: `search` each planned track → take the original studio version with status PLAYABLE;
   skip live / remix / karaoke / sped-up / podcast results. Note BPM where it matters (runs).
   Search **one track per call** — a query naming several tracks returns a generated playlist, not the tracks.
   Restricted / filtered by licensing → **keep the pick** (it was chosen for taste) and mark it
   "check in the app"; put a connector-visible substitute next to it as a spare. Don't silently swap a
   loved artist for a weaker match just because the connector can't see it.
2. Show the verified list with Spotify links; wait for an explicit "yes".
3. **Create**:
   - Ask `generate_playlist` with the job, the length in minutes, and the exact tracks named in the prompt
     ("Create a private playlist of exactly these tracks in this order: …").
   - Tracks the connector can't see can't go in through it either: list them for the person to add
     in the app (fallback below), or deliver the whole playlist as the text list.
   - Then compare the result (playlist card in the chat, or the person looks in the app) with the list:
     count, missing tracks, order. Report what changed.
     If it ignored the list, offer the fallback below — don't pretend it matches.
4. Save the final text file (with link) either way.

## Fallback: text list
Output `Artist — Title` lines with the Spotify links from `search`. The person adds them to a new playlist
in the app (search → "Add to playlist"), or likes them and sorts later.

## Advanced: exact playlists through the person's own developer app
If the person has Spotify Premium and wants exact track lists, they can register their own app at
developer.spotify.com (development mode: up to 5 users, Premium required). The Web API still allows
`POST /me/playlists` and `POST /playlists/{id}/items` (renamed from `/tracks` in February 2026);
search returns at most 10 results. Recommendations, related artists and audio features are closed to new apps.
Use it only to create playlists from the list; keys in the person's keychain, never in files.

## Not used, on purpose
- Building the taste profile from the Spotify Web API through a custom app: Spotify's Developer Policy
  restricts profiling users and feeding Spotify content to AI models, and new apps are limited to a
  handful of users. The profile comes from the person.
- Automating the web player (clicking with a browser): against Spotify's user terms.
