# YAADNAMA full-bleed visualizer V3 — approval proof

Status: Raabta 42-second design pilot and Gharq still proof; V2 approved outputs remain untouched. The right half retains the original thumbnail artwork. Dark warm feathered left matte removes the thumbnail's baked text; collection, title, native title, editorial lines, vocal-aligned lyrics, spectrum and progress are placed on the left. No paid generation, publication or Hummm changes.

Use the existing parent-branch album_manifest.json. Extract its track object, e.g.:
```sh
python -c 'import json; print(json.dumps(json.load(open("production/youtube-visualizer/album_manifest.json"))["Raabta"],ensure_ascii=False))' > raabta.json
python production/youtube-visualizer/full-bleed/render_full_bleed.py raabta.json "Raabta — Yaadnama.mp4" "02_Yaadnama_Raabta_Official_Audio_1080p.mp4" Raabta_V3.mp4 --offset 9 --duration 42 --preview Raabta_V3.png
```
Dependencies: FFmpeg, Python, NumPy, SciPy, Pillow; Montserrat, Playfair Display and Noto Sans Devanagari font files as specified in renderer (adjust --font-root as needed). Backdrop accepts image or original official-audio video (takes its 5s frame). For full album runs, set offset 0 and duration to each master duration; assess text fit and art per track, check vocal cue timing and rendered playback, and preserve original audio stream where practical (pilot AAC re-encoded). Require owner approval of layout before batch V3 render. No deployment.
