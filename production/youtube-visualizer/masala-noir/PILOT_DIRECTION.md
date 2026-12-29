# Masala Noir — Visualizer pilot proposal (30 December 2026)
Owner approved YAADNAMA's visualizer architecture and requested Masala Noir production beginning with a pilot and colour direction (no YouTube publication).

## Proposed adaptive collection identity
Shared: dark nocturnal stage, high-contrast ivory text, brass typography and separators, album-specific artwork, audio-reactive spectrum, timeline, synchronized lyrics. Preserve XYLYX Studios/Hummm placement and 16:9 architecture. This does not change Hummm.
- **Global Edition / Vol I:** obsidian #100D13, oxblood #36101B, antique gold #F3BC66, ember #F36D4D, electric rose #E34C80, ivory #FFF1D6. Frequency bands transition through the three warm accents. No random flashes.
- **Indian Edition / Vol II (proposed, not yet rendered):** ink #120E19, deep aubergine #39162E, saffron #FFB44C, rani pink #D94E88, brass #D5A65C and ivory #FFF2D9. Adapt individual accent hues to the existing regional artwork, retaining the shared palette family.
- Do not reuse the Yaadnama warm-earth palette for all tracks, nor apply neon nightclub colours indiscriminately.

## Pilot
Aag Laga De — Global Edition / Latino. Master: Aag_Laga_De_Masala_Noir_Final.mp3 supplied in the user's saved files; embedded Suno clip ID 9c6e2d1c-a294-4a6f-8162-de293694f50f. Exact song artwork: Retro Masala Latin Night.png from the user's saved files. Audio analysis indicated female/backing vocals, timbales, 124 BPM; mambo-funk refers to its production direction. No new generation.
Render 42 seconds beginning at 27.5 s of the final master to include verse/chorus. Suno alignment belongs to the same clip ID, but supplied final MP3 is 172.536 s versus 174.28 s in Suno. Pilot timings therefore require listening review, particularly if the recording was trimmed. No full production timing manifest approved yet. Audio converted MP3 to AAC for MP4 compatibility; no music regenerated.
Command (from repository root):
```
python production/youtube-visualizer/masala-noir/render_masala.py production/youtube-visualizer/masala-noir/aag_laga_de_pilot.json "Aag_Laga_De_Masala_Noir_Final.mp3" "XYLYX_Masala_Noir_Aag_Laga_De_Pilot.mp4" --artwork "Retro Masala Latin Night.png"
```
Same font/dependency requirements as YAADNAMA. Output remains private until explicit publication approval. Pilot colour approval and audible timing approval gate subsequent Global/Indian Edition production.
