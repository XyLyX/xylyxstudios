# YAADNAMA — Volume I | Video visualizer production
Owner approved the 42-second Raabta pilot V2 on 29 December 2026 and then requested the full eight-track set. Remain on the production review branch; no Hummm modifications and no publication.

## Approved assets
- Owner's original `Yaadnama.zip`, eight 824×1464 source MP4s with supplied audio. Every archived MP4 matched the SHA-256 in the saved Yaadnama_Manifest.json. See album_manifest.json for file identity.
- Owner's earlier `YAADNAMA_Volume_I_YouTube_Release_Pack.zip` for cinematic artwork. Extract the right-hand unlettered area from each full-size official-audio video. Raabta uses the exact image crop from the approved prototype (3). The crops are track-specific, with no generated imagery or substitutes.
- Song-specific selected Suno clip IDs from the owner's own library, matched using title, selected/liked state and duration within 0.36 s; no music downloaded or generated. Word-level model alignment matched every line of the corresponding Suno lyric sheet. The archived source itself is the production authority; except for previously verified Raabta's pilot against its archive, the Suno-to-archive mapping is an identity inference, not an independent audio fingerprint match. Final listening review required.

## Commands
Run from repository root. Requirements: Python, NumPy, SciPy, Pillow with RAQM, FFmpeg (H.264 + AAC copy), fonts specified in render_album.py.
1. Extract the user's original MP4s into work/masters/.
2. Extract the release pack into work/release/; place the original Raabta pilot in chat_files/<subfolder>/.
3. Run `python production/youtube-visualizer/extract_album_art.py` to create the seven artwork crops plus Raabta image.
4. Split album_manifest.json into per-track work/manifests/01_Gharq.json through 08_Alvida.json matching the album order.
5. Render using `python production/youtube-visualizer/render_album.py work/manifests/01_Gharq.json "work/masters/Gharq — Yaadnama_ Acoustic Ghazal.mp4" "01_Gharq_Visualizer_1080p.mp4" --full --artwork work/art/Gharq.jpg`.
The batch wrapper render_all.py follows the same naming/layout and writes to /mnt/data/YAADNAMA_Volume_I; adapt the output location locally as needed.

## Visual and audio
The approved pilot's structure, typography and warm earth/ivory/brass palette persist, with track-specific description and recorded-audio musical tags. The renderer generates a true 64-band spectrum and uses exact phrase-level starts/ends, with no active lyric between voiced phrases. It caches lyric panels for batch throughput. 1080p, 24 fps, H.264, copied original AAC audio; the encoder's fast preset is chosen for review renders. Original audio is never regenerated, normalized, or edited.

## Acceptance
Verify eight file identities, duration, codec, frame count, audio identity, lyric onset/end/gap logic and representative output frames. Human listening approval remains the final gate before publication. No paid generation credits used. 
