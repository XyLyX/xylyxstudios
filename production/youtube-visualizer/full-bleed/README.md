# YAADNAMA V3 full-bleed visualizer — recovered original editable source

Recovered on 2026-12-30 from the original workspace, not reconstructed from published videos. This is exclusively a YouTube production utility. It is not Hummm and has no deployment or upload logic.

## Inputs
- `yaadnama_v3_manifest.json`: all 8 approved song records in the original release order (118 lyric cues). Each cue has `text`, `start`, and `end` in seconds, and each song records the selected Suno master ID, duration, archive name, SHA-256, and provenance. The manifest records Suno stored-word alignment as the source. These are recovered timings, not a new human listening sign-off.
- Masters: the eight original approved audio-containing MP4s from the owner's `Yaadnama.zip` (Library ID `libfile_9dd8a49d0d60819192a263ab9a507735`; verify individual SHA-256 against the manifest).
- Backdrops: the eight earlier `*_Official_Audio_1080p.mp4` files under `YAADNAMA_Volume_I/Videos` inside the owner's `YAADNAMA_Volume_I_YouTube_Release_Pack.zip` (Library ID `libfile_926e191bfa6c8191b86711b5bab5dc7e`). The renderer extracts a frame at 5 seconds; right-side art remains untouched by the overlay.
- Python 3.12, ffmpeg + ffprobe with libx264/AAC, NumPy, SciPy, Pillow with RAQM (Devanagari shaping); dependencies in `requirements.txt`.
- Fonts under `/usr/share/fonts/truetype` (or provide the same relative structure via `--font-root` for single render): `artifacts/montserrat/Montserrat_400Regular.ttf`, `Montserrat_700Bold.ttf`, `artifacts/playfair-display/PlayfairDisplay_400Regular.ttf`, `noto/NotoSansDevanagari-Regular.ttf`, `NotoSansDevanagari-Bold.ttf`. Use corresponding open-licensed fonts, not arbitrary substitutes.

## Commands

Run from this directory after extracting the two input archives into separate folders. Install dependencies in an isolated virtual environment.

```sh
python -m pip install -r requirements.txt
python validate_manifest.py yaadnama_v3_manifest.json /path/to/masters
python render_batch.py yaadnama_v3_manifest.json /path/to/masters /path/to/previous-release/Videos /path/to/output --workers 2 --work /path/to/scratch/manifest-previews
python qa_batch.py yaadnama_v3_manifest.json /path/to/masters /path/to/previous-release/Videos /path/to/output
```

For an individual pilot, extract its entry into a JSON file and set a bounded offset/duration:

```sh
python -c 'import json; open("raabta.json","w").write(json.dumps(json.load(open("yaadnama_v3_manifest.json"))["Raabta"],ensure_ascii=False,indent=2))'
python render_full_bleed.py raabta.json "/path/to/masters/Raabta — Yaadnama.mp4" "/path/to/previous-release/Videos/02_Yaadnama_Raabta_Official_Audio_1080p.mp4" raabta-pilot.mp4 --offset 10 --duration 15 --threads 2
```

Pilot renders encode audio; full renders stream-copy the original audio. The output is 1920×1080 / 24 fps with active line only during its recorded cue. The active marker is intentionally absent in instrumental gaps.

## Recovery validation (2026-12-30)
- All 8 master SHA-256 hashes matched; all 118 cue intervals are bounded, ordered, non-overlapping, and correctly resolve at onset/end/mid-gap.
- Rendered a fresh 15-second Raabta smoke test using original source, master and prior release backdrop. FFprobe reported H.264 1920×1080 at 24 fps and AAC, both streams 15.000 seconds. Active marker was detected at source 13.0 seconds; marker absent at source 19.25 seconds, the gap.
- Earlier published V3 QA reports exact eight-track master audio packet hash, 1080p/24fps, and sampled marker/right-art validation, but explicitly says full listening review pending.
- This confirms recoverability and a functioning renderer; it is not a newly rendered full album, new vocal alignment, or a complete independent listening review. No external publication or paid generation is triggered by these scripts.

Never modify the Hummm website from this directory. Never automatically upload, replace, delete or publish YouTube videos. Review full songs against the vocal performance and obtain owner approval before a future release.
