# Heer Ranjha Da Rang — production and delivery gate

Status: IN PRODUCTION. No release master exists yet.

## Locked references
- Couple: Sikh male lead, burnt-orange turban and beard; female lead in emerald green.
- Haveli master: Artlist uploaded reference (stored in Artlist; not in this repository).
- Existing 10-second image-to-video test: Artlist generation `01a28e95-d316-723b-a5bb-bb12b13fce61`.
- Ensemble keyframe: Artlist generation `01a28eb2-ac9d-759c-8914-90879e833901`.
- Soundtrack: original 90.024-second stereo MP3. Obtain verified master from original source, not from a preview.

## Delivery contract (mandatory before further full production)
1. Collect source MP4 clips and original MP3 from their provider URLs **on a GitHub Actions runner or other external build machine**, never by downloading a completed large file from ChatGPT.
2. Verify all downloads with `ffprobe`; record SHA-256 for every asset.
3. Create a deterministic FFmpeg edit manifest with shot in/out points and soundtrack timing. Do not stretch or loop shots silently.
4. Render one 1920x1080 H.264/AAC master. Verify duration, frame size, audio stream, and full decode with FFmpeg.
5. Publish MP4 as a GitHub **Release asset** or workflow artifact; verify it downloads from github.com on a separate client before declaring delivery complete.
6. Keep the source manifest, edit decision list, checksum and production notes in this repository.
7. No additional Artlist spending until export path is proven with a small sample video.

## Important limitations
- GitHub's normal repository file API is for source text, **not** a 535 MB MP4.
- A GitHub Actions workflow cannot reconstruct footage unless the original media files are accessible to its runner via authenticated or valid signed URLs.
- Signed provider URLs may expire. Do not hardcode credentials or access tokens in commits.
- Passing an Artlist generation ID alone does not provide the video bytes to GitHub.
- The full film is not published; do not announce it as complete until the above checks pass.
