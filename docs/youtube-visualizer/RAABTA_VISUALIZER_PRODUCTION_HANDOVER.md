# XYLYX Studios — YouTube Song Visualizer Production Handover

## Production freeze — 2026-12-30 (current operating mode)

Owner approved transition to audience growth and the catalogue organization has been completed. The existing design and published video IDs are frozen. See [Production Freeze and Audience Growth Handover](PRODUCTION_FREEZE_AND_AUDIENCE_GROWTH_HANDOVER.md) for the final verified catalogue (102 public Music videos, 21 Originals, eight YAADNAMA tracks, 12 playlists), 102-thumbnail visual review and open independent auditory QA limitation. Existing technical validation is not a full listening review; only reopen production for a verified defect or owner-approved new release.

## Editable source recovery — 2026-12-30 (latest update)

**Recovered and committed** the original V3 full-bleed renderer, batch rendering script, batch QA script, and the complete eight-song timestamp manifest under [production/youtube-visualizer/full-bleed](../../production/youtube-visualizer/full-bleed/README.md). Source recovery closes the previously reported editable-renderer and timestamp gap. It is the original code recovered from the workspace, not a simulated reconstruction.

- All eight original archived masters matched their expected SHA-256 hashes. All **118 lyric cues** passed timing bounds, ordering, overlap and onset/end/gap-state validation.
- New executable manifest validator and pinned Python dependencies committed; README documents exact source archives, fonts, pilot, batch render and QA commands.
- A fresh 15-second Raabta smoke render passed: H.264 1920×1080, 24 fps, 15.000-second video and AAC audio; active marker present at 13.0 s of the master and absent during the 19.25 s vocal gap. This verifies renderer execution, not newly performed vocal alignment.
- Earlier published V3 outputs remain untouched. Complete independent listening review remains pending; do not conflate the recovered Suno alignment and technical QA with a fresh listening sign-off.
- No changes to Hummm, no YouTube edits, and no generation credits used in this recovery.

## Current status — 2026-12-30 (supersedes the original hold)

**YAADNAMA Volume I V3: owner-approved for publication; all eight full-length uploads are public.** Verified in YouTube Studio on 30 Dec 2026. The older eight uploads were deleted by the owner; their old links and engagement do not transfer. This work is for YouTube only; Hummm website/source/deployment unchanged.

### Canonical release inventory
| Order | Track | Video ID | Duration (s, local master) |
|---|---|---|---:|
| 01 | Gharq | gBUVnqDWL1A | 176.405 |
| 02 | Raabta | EzZGC6cFSXw | 176.400 |
| 03 | Khalish | pI0uBfFxbkg | 179.200 |
| 04 | Justuju | 6b4Y1n2Rtk4 | 174.805 |
| 05 | Sukoon | N1Ow7J2DbKc | 181.205 |
| 06 | Aks | B8q4ijmIy9A | 183.210 |
| 07 | Rind | MdSuauLD77w | 179.605 |
| 08 | Alvida | gv5yFU9z2Vg | 181.610 |

Public album playlist (manual order, tracks 01–08): https://www.youtube.com/playlist?list=PLWh_LrXwtDU0  
Public Originals playlist (all eight also included): https://www.youtube.com/playlist?list=PLCWoIbKe7K0E  
Title convention: `Song (native-script title) | Official Audio | Yaadnama Vol. I | XYLYX Studios`. Do not use “Official Lyric Visualizer” in video titles. Keep the song-specific description and musical highlights, artwork, audience setting, and AI-assisted production disclosure.

### Channel maintenance (verified 30 Dec)
- YAADNAMA promoted to first position within the existing Flagship Music Collections homepage section; four existing flagship playlists preserved. Homepage layout published.
- Studio playlist inventory: 12 total, all public, no same-name duplicates. Single Ishq After Dark playlist retains seven tracks (https://www.youtube.com/playlist?list=PLGW17hF2EooI). The three previously audited redundant playlists and the redundant Hindi & Punjabi Romance playlist were already absent when checked; no further deletions performed.
- Restored and verified the related-video links for Shorts: Raabta `RBRe8QUYeXQ` → `EzZGC6cFSXw`, Aks `wPK21yaDfiM` → `B8q4ijmIy9A`, Sukoon `HfyfesU4p5o` → `N1Ow7J2DbKc`. Do not delete or reupload these Shorts.
- All eight V3 titles, public visibility, thumbnail presence, description/music highlights, and album order verified. Individual listening and frame-by-frame artwork review remain separate from metadata verification.

## Approved V3 design (supersedes prototype layout)
- 1920 × 1080, 24 fps, 16:9. Use the existing song-specific cinematic thumbnail artwork as the backdrop, preserving the recognizable right half (do not create generic artwork or spend generation credits without approval).
- Left half: album label, track title, native-script title where applicable, song-specific concept, musical highlights, synchronized lyrics and branding. Maintain high contrast, generous margins, readability and the warm charcoal/amber aesthetic appropriate to YAADNAMA.
- The currently sung lyric alone is highlighted. In instrumental sections, intros, gaps and outros the active marker must be absent. Use approved track-specific vocal timing; never apply one global shift or uniformly spaced lyric timings.
- Preserve the selected master audio, not a newly generated or remixed track. No changes to Hummm.
- The album's approved thumbnails remain the custom YouTube thumbnails.

## Reusable production checklist (future collections)
1. Resolve the exact approved song master, full final lyrics, artwork, metadata, native script and track order. Record master identity and source provenance.
2. Listen to that exact master. Align each sung phrase's onset and end, including repetitions and vocal gaps; don't infer timestamps from text length. Use an ordered UTF-8 per-song timing manifest with start_s, end_s, and lyric text. Reject overlaps, negative times and times beyond the audio duration. Review uncertain timings with the owner.
3. Build the video using the approved V3 template and song-specific data. Preserve the right-side artwork and the left-side layout. Treat the visualizer, Hummm, and the upload metadata as separate systems.
4. Render a short pilot first, inspect lyric transitions with audio, seek feedback, then render full-length. Use 1080p MP4, H.264-compatible video and the approved audio master; use stream copy where container/codec compatible.
5. Run technical QA: ffprobe for video resolution, frame rate, stream durations and codecs; compare audio packet hashes to master where stream copy is used; inspect lyric marker at each transition and instrumental gap; compare right-side art against the reference. Record status and limitations. A marker check alone is not listening verification.
6. Require full listening review for every song and owner approval before publication. Retain review sheet, editable source, timing manifests and QA report. Do not overwrite or delete published videos to “replace” them without separate owner approval; YouTube upload IDs change on reupload.
7. Publish only approved masters with title convention above, song-specific descriptions, musical highlights, custom thumbnail, Music category, audience and required disclosure. Verify public status; add to collection playlist in album order and Originals as requested. Repoint affected Shorts related-video links to the new master; audit playlist duplicates without losing any tracks.
8. Record final IDs and verification evidence in the repo. No generation charges, Hummm modifications, or batch publication without owner approval for that specific release.

### Recoverability and QA evidence
- Saved files: [V3 technical QA JSON](https://chatgpt.com/library?file_id=libfile_3a0a7c32b7f08191ae118179076be522&account_id=personal), [V3 review sheet](https://chatgpt.com/library?file_id=libfile_5637498bfea8819184dbf6481c27041a&account_id=personal), and all eight individual V3 MP4s in XylyX Studios Library (named `01_Yaadnama_Gharq_Visualizer_V3_1080p.mp4` through `08_Yaadnama_Alvida_Visualizer_V3_1080p.mp4`).
- Existing QA file reports 1920×1080/24 fps for all eight, exact audio packet hash match, matching sampled marker states, and right-side artwork mean absolute pixel errors of approximately 1.45–1.55. Each entry explicitly says **technical QA passed; full listening review pending**. These are recorded prior checks, not a newly performed complete listening review.
- **Editable renderer and complete per-song timestamp manifests have now been recovered and committed.** See the latest recovery section above; keep the approved V3 files as visual reference and use the source README to reproduce renders.
- Preserve original historical handover below; its initial ON HOLD status and left-art/right-text layout have been superseded only for the published YAADNAMA V3 release.

---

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
