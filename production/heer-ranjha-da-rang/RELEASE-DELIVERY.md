# Heer Ranjha Da Rang — release delivery record

**Status:** final 1080p v2 file verified locally, NOT YET uploaded as a GitHub Release asset.

- Filename: `Heer_Ranjha_Da_Rang_Final_1080p_v2.mp4`
- Duration: 90.000 seconds
- Resolution: 1920 × 1080
- Streams: H.264 video / AAC audio
- File size: 190,501,551 bytes
- SHA-256: `e8200756d3b85a06ad07cd7d6b93fa249d3d8e793739f7874ff7ecd551e13287`
- Source: final approved editorial candidate in ChatGPT conversation file attachment.

## Publishing the verified file

1. Download the MP4 attachment to your laptop.
2. Open https://github.com/XyLyX/xylyxstudios/releases/new
3. Create tag `heer-ranjha-da-rang-v1.0`, release title `Heer Ranjha Da Rang — XYLYX Studios`.
4. Drag the MP4 into the **Attach binaries** area; wait for upload completion; publish release.
5. Download the Release asset on another device/browser and verify:
   `Get-FileHash .\Heer_Ranjha_Da_Rang_Final_1080p_v2.mp4 -Algorithm SHA256`
6. Compare to the checksum above. Do not announce completion if hashes differ.

Do not commit the large MP4 to the source-code repository. If the ChatGPT attachment cannot be downloaded, this route cannot proceed until the file is transferred to an accessible external host or reconstructed on a GitHub Actions runner. The previously tested Artlist URL workflow does not automatically have access to this finished local MP4.

**Editorial caveat:** technical decode passed; full beat-by-beat listening review is not certified.
