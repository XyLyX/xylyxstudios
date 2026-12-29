# XYLYX Studios — Yaadnama / Raabta corrected pilot

Status: **Private review, not published.** Historical reference: handover at commit 24f8d20. Existing wired-globe renderer is unrelated and unchanged. The approved Raabta layout was reconstructed from the supplied prototype rather than claimed recovered.

## Inputs
- Owner's archive `Yaadnama.zip`: `Yaadnama/Raabta — Yaadnama.mp4`.
- Owner's `XYLYX_Yaadnama_Raabta_Visualizer_Prototype(3).mp4`, used only to extract approved artwork.
- Confirmed matching duration 176.4 seconds and selected/liked Suno library clip `91581eef-4c73-407b-ba28-b006b057dc92`.
- Suno word-level alignment provided all tokens with success=true; line spans group each stanza's tokens, retaining actual pauses and repeated lines. Analysis tags detected soft male vocals, tabla, flute and guitar. Source media stay in the owner's private library and are not committed.

## Reproduce
Install FFmpeg, NumPy, SciPy and Pillow with RAQM support. Fonts: Montserrat Regular and Bold, Playfair Display Regular, Noto Sans Devanagari Regular and Bold. The default font-root matches the production environment; arrange these fonts at the paths in the renderer or set --font-root accordingly.

```bash
python production/youtube-visualizer/render.py \
  production/youtube-visualizer/raabta.json \
  "Raabta — Yaadnama.mp4" "Raabta-corrected-pilot.mp4" \
  --reference "XYLYX_Yaadnama_Raabta_Visualizer_Prototype(3).mp4"
```

For the full master only after owner approval, add --full. For other tracks provide a new manifest with exact recording-specific lyrics and alignment, source audio, and --artwork pointing to the approved still. Never reuse Raabta timestamps for another song.

## Pilot validation
- 42.000 seconds, 1920×1080, 24 fps, H.264/AAC.
- Original prototype audio cross-correlates with the archived master at exactly +9.000 seconds on five five-second windows, all correlation scores >0.9999998.
- Corrected render audio correlation to original prototype is 0.9998389 after AAC encoding.
- All 15 line onset/end/gap logic tests passed. First four lyric onset times in the excerpt: 2.614, 10.581, 24.772, 32.748 seconds. Highlight ends: 9.899, 17.007, 31.069, and 39.231.
- Visual spot checks confirm the first lines, instrumental gap, third/fourth lines and spectrum motion. Layout and design preserve the approved warm charcoal/gold architecture, with reconstructed typography/background and additional editorial lines.
- Alignment is model-derived; no direct human listening review has occurred. Owner must review the audible sync before approving full-length release or batch expansion.

No Hummm changes, no publication, no paid generation. The video is a private approval artifact, not a source-controlled binary.
