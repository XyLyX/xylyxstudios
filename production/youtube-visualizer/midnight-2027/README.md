# MIDNIGHT 2027 — Production source
The Party Never Ends | XYLYX Studios | Songwriter: Navvyn
- Use the five approved MP4 inputs in nye2027/source/NYE2027 and selected 22:06 MP3 under upload/. The shorter WAV is intentionally excluded.
- `render_midnight.py` is an adaptation of the recovered XYLYX full-bleed layout and uses no generated music. It requires FFmpeg + libass, Python, Pillow, NumPy, SciPy, and Montserrat fonts. It reads the approved alignment and fingerprint map and generates 30 fps H.264 video. Run in the workspace root, optionally specify track IDs.
- `alignment.json` contains authorized Suno original word alignments (all words marked successful). Overlapping source spans are resolved at the next line onset. No upcoming line is displayed. Intervals account for pauses.
- `match_mix.py` calculates source-to-mix fingerprints and time scaling. The continuous mix uses the matching start offsets and smooth colour transitions for the dynamic effects; the main DJ booth artwork remains consistent.
- `qa_midnight.py` checks media integrity, output dimensions, audio preservation, full decode, thumbnails, tempo and lyric interval integrity.
- Canonical prior renderer recovered as `recovered_render_full_bleed.py`. Prior approved design reference: repo docs/youtube-visualizer/RAABTA_VISUALIZER_PRODUCTION_HANDOVER.md and VISUALIZER_COLOUR_STANDARD.md.
- Artworks were generated specifically for the supplied colour palettes. The motion is slow camera pan, moving atmospheric particles, subtle bass-responsive beams and full-width audio-responsive spectrum/progress; the artwork is not a generated moving scene.
- After rendering, run `python nye2027/final/Source/cfr_finalize.py 01 02 03 04 05 06`. This converts the nominal frame timing to exact 30 fps CFR, retains the output audio packets, and preserves the duration. All five individual source AAC streams are remuxed without lossy re-encoding; flagship MP3 is encoded once to 320 kb/s AAC to satisfy the handover.
- The source artwork files are separate from the source code package and reside in the accompanying Artworks/Thumbnails ZIP.
