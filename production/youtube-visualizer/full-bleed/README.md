# YAADNAMA full-bleed visualizer V3 — approval proof

Status: Owner approved the Raabta 42-second design pilot and Gharq still proof. Full eight-track V3 production authorized; V2 approved outputs remain untouched. The right half retains the original thumbnail artwork. Dark warm feathered left matte removes the thumbnail's baked text; collection, title, native title, editorial lines, vocal-aligned lyrics, spectrum and progress are placed on the left. No paid generation, publication or Hummm changes.

Use the existing parent-branch album_manifest.json. Extract its track object, e.g.:
```sh
python -c 'import json; print(json.dumps(json.load(open("production/youtube-visualizer/album_manifest.json"))["Raabta"],ensure_ascii=False))' > raabta.json
python production/youtube-visualizer/full-bleed/render_full_bleed.py raabta.json "Raabta — Yaadnama.mp4" "02_Yaadnama_Raabta_Official_Audio_1080p.mp4" Raabta_V3.mp4 --offset 9 --duration 42 --preview Raabta_V3.png
```
Dependencies: FFmpeg, Python, NumPy, SciPy, Pillow; Montserrat, Playfair Display and Noto Sans Devanagari font files as specified in renderer (adjust --font-root as needed). Backdrop accepts image or original official-audio video (takes its 5s frame). For full album runs, set offset 0 and duration to each master duration; assess text fit and art per track, check vocal cue timing and rendered playback, and preserve original audio stream where practical (pilot AAC re-encoded). Require owner approval of layout before batch V3 render. No deployment.

## Full album production
Use the original verified owner archives, not the pilot audio. The batch renderer uses the existing album manifest and original artwork from the official audio files. The full mode copies AAC without re-encoding.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python production/youtube-visualizer/full-bleed/render_batch.py production/youtube-visualizer/album_manifest.json work/masters work/release/YAADNAMA_Volume_I/Videos /mnt/data/YAADNAMA_V3
python production/youtube-visualizer/full-bleed/qa_batch.py production/youtube-visualizer/album_manifest.json work/masters work/release/YAADNAMA_Volume_I/Videos /mnt/data/YAADNAMA_V3
```
No YouTube publication, paid generation, or Hummm modification is authorized. Original V2 outputs are retained. The album manifest retains the previous alignment-source caveat: except for Raabta, source-to-selected Suno alignment identity is inferred from verified title/selection/duration; complete human listening review remains the final release gate.
