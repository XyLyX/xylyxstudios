# XYLYX Studios — mandatory lyrics release standard

Effective 22 December 2026. Applies to every new release and to the existing catalogue as a backfill. Applies separately to each recording, mix, edit, reprise, remaster, and continuous mix. The public website repo never stores unreleased lyric text: the private master register and source pack retain it until clearance for public release.

## One canonical lyric record per approved recording

1. Match and lock the exact master audio (Suno clip ID or equivalent source ID, filename, duration, checksum where available). Artist: **XylyX Studios** (use the existing DistroKid artist identity).
2. Capture original source lyrics and recording-specific alignment, preserving source and native script. Treat Suno metadata and automated alignments as drafts until checked against the actual selected audio. Remove non-vocal production cues; retain sung/spoken content and all actual repetitions, including ad-libs. Preserve the lyricist's dialect and wording.
3. Listen to the exact master and correct omissions, extra repetitions, pronunciation/transcription errors and timings. Mark only the checked original as verified. A mix with different lyrics or timing needs its own record; a new video cut needs captions offset to match that video.
4. Maintain UTF-8 original-language plain lyrics, platform-normalized distributor text, timed line cues (SRT and WebVTT), optional transliteration/translation (clearly labeled), language/script, source/master identity, review date, and platform delivery receipts. Never fabricate artist, songwriter, composer, rights or translation credits.
5. Track plain lyrics, synced lyrics, YouTube captions, website lyrics, and post-publication verification separately. A true instrumental requires an explicit reviewed declaration; do not invent lyrics.

## Release destinations

| Destination | Required release operation | Completion evidence |
| --- | --- | --- |
| YouTube | Upload original-language timed SRT through Studio > Subtitles (also possible during upload). Verify captions play in sync for the exact video edition. Optionally add approved transliteration/translation tracks and a lyric-page link in the description. | Video ID, language, captions published date, playback QA |
| DistroKid | Submit plain lyrics from the existing release/lyrics dashboard using only the performed words. After approval, create synced lyrics where eligible. Do not re-upload an existing audio release just to add lyrics. | DistroKid release/track ID or ISRC, plain status, synced status, delivery verification |
| Website | Render approved original lyrics in a readable, responsive Lyrics section on the public track page; optional approved alternative-script/translated versions. Enable timed captions for video, via the player or YouTube captions. | Public URL, approved lyric revision, captions QA |

DistroKid formatting: omit headings, performer names and non-vocal directions; write repetitions explicitly; use suitable stanza breaks and line length; remove terminal punctuation except questions/exclamations, capitalizing as appropriate to the language; spell out small numbers as required, and do not censor words unless censored in the recording. Do not normalize indigenous-language spellings or ad-libs blindly.

Plain lyrics delivery is free on all DistroKid plans. Synced delivery depends on plan and destination: Spotify, Tidal, Instagram, and Facebook may need the per-artist Lyric Blaster subscription. Obtain explicit approval before any paid service or extras; do not claim that one subscription covers every platform until verified in the account. Monitor plain approval first and confirm downstream appearance; platform approval/delivery is not immediate.

## Website implementation

The static /music/ generator blocks a published vocal release without master-specific reviewed lyrics, approved timing and video-caption evidence. The first variant is the original, followed by optional transliteration or translation. Lyrics will be rendered as escaped text, with original-language script and automatic direction for Urdu. Pending releases do not display draft lyrics.

Example manifest entry (fictional placeholder text only; never commit unpublished lyrics):

```json
{
  "status": "published",
  "media": {
    "type": "youtube",
    "id": "XXXXXXXXXXX",
    "captions_verified": true
  },
  "lyrics": {
    "status": "verified",
    "master_id": "exact-master-id",
    "reviewed_on": "2026-12-22",
    "timing_status": "verified",
    "variants": [
      {"kind":"original","lang":"ur","label":"Original Urdu","text":"Approved performed lyric text"},
      {"kind":"transliteration","lang":"ur-Latn","label":"Roman Urdu","text":"Approved transliteration"}
    ]
  }
}
```

For an MP4, supply the matching original-language caption track under media.captions. For a genuine instrumental use lyrics.status = "instrumental" with master_id and reviewed_on. Run `node tools/test-lyrics.mjs`, `node tools/build-music.mjs --check`, then rebuild the catalogue. The three older hand-authored pages (/peat-by-pollution/, /tere-naa-di-kahaani/, /tumhe-likhun-to-kya-likhun/) require a verified lyric-section backfill; migrate their content or add the same accessible section when the exact masters have been checked. Do not change their current canonical URLs.

## Backfill and recurring checklist

- Existing tracks: reconcile the artist's DistroKid dashboard and YouTube IDs before uploading lyrics; match duplicates by ISRC/master ID, not title.
- New songs: capture source lyrics, alignment, final master, artwork and distribution metadata in the same release package.
- At upload: verify that the approved master and lyric version match, reserve lyric captions, and record status in the private master register.
- After upload: verify actual visible lyrics or caption playback on each destination; distinguish submitted, approved and visible; record any platform limitation or paid decision.
- Any changed recording or cut invalidates timing approval until rechecked. If a release has multiple versions, do not reuse timestamps automatically.

## Platform references (checked 22 December 2026)

- YouTube: https://support.google.com/youtube/answer/2734796
- DistroKid adding lyrics: https://support.distrokid.com/hc/en-us/articles/360013534574-Adding-Lyrics-to-Your-Music
- DistroKid synced lyrics: https://support.distrokid.com/hc/en-us/articles/360039436134-How-Do-I-Get-Synced-lyrics-for-My-Songs
- DistroKid delivery destinations: https://support.distrokid.com/hc/en-us/articles/360039436194-Where-Will-My-Lyrics-Show-Up
- DistroKid formatting: https://support.distrokid.com/hc/en-us/articles/360050506673-Correcting-Rejected-Lyrics

## Continuous operational gate

Use the [all-platform release checklist](all-platform-release-checklist.md) and private per-master receipt for every new release and catalogue backfill. Run `node tools/check-release-readiness.mjs --preflight /private/receipt.json` before uploading and `--complete` with the same receipt after each planned destination is confirmed visible. These checks enforce evidence-field consistency; they do not replace listening review or actual platform verification.
