# XYLYX Studios — YouTube Song Visualizer Production Handover (ON HOLD)

Status: **Deferred by owner on 2026-12-29. No implementation or publishing authorized now.**

## Scope and separation
This is a reusable **XYLYX Studios YouTube video visualizer** for original songs. It is **not Hummm**. Do not modify the Hummm website, repository, playback lyrics, deployment, or branding implementation as part of this work without separate explicit authorization.

## Existing approved reference
- Reference: `XYLYX_Yaadnama_Raabta_Visualizer_Prototype(2).mp4` (uploaded in conversation; not committed as editable source).
- Prototype approximately 42 seconds, 1920 × 1080, Yaadnama Volume I — Raabta.
- Approved presentation: warm charcoal/gold, artwork on left, track information and three-line lyric display on right, highlighted current line, audio spectrum, progress bar, XYLYX Studios and Hummm endorsement/link.
- Approval applies to **visual design**, not lyric sync or full-length publication.
- Reported defect: current highlighted lyric is one line ahead of actual sung words. Screenshot at 0:21 shows second line highlighted while previous line dimmed; this screenshot alone does not prove precise onset times.

## Required future work
1. Recover any original rendering source from prior project assets; if unavailable, reconstruct a maintainable renderer from the reference.
2. Use full approved song master audio and final lyrics, with per-line vocal-onset and end timestamps aligned to the actual recording; no generic line offset, uniform-duration assumption, or reuse of timestamps between tracks.
3. Preserve visual design; make lyric state follow sung phrases, with deliberate handling of intro, pauses, instrumental sections, repeats, and outro.
4. Render and inspect corrected **42-second Raabta** test; review line transitions against audio before accepting.
5. Render full-length Raabta Take 2 once its approved master audio and final lyric sheet are accessible.
6. Save editable renderer, song timing manifests, validation instructions, and reproducible render command in this repository.
7. After validation, expand to Yaadnama Volume I, then Masala Noir and independent releases, song-by-song.
8. Prepare YouTube 16:9 publication assets; no YouTube upload until reviewed and authorized.

## Acceptance gates
- Lyric line never consistently leads the voice; inspect transitions throughout and verify no drift.
- Song-specific audio and lyrics, correct ordering and script, accurate song metadata.
- Design unchanged from approved reference unless separately requested.
- Reproducible render with saved source; no dependency on Netlify AI Agent Runner.
- No edits to Hummm.
- Do not claim source recovered, synchronization fixed, or production ready until verified.

## Resumption trigger
When owner asks to resume the YouTube visualizer, open this handover and locate the original prototype, full-length Raabta Take 2 master audio, final lyrics, and any editable rendering source. Work remains **on hold** until then.
