# Music video catalogue (/music/)

The `/music/` catalogue and the 11 release pages are static HTML generated from
one manifest, `music/releases.json`. The homepage, `/works/`, the sitemap and
all existing routes are separate and are not touched by this catalogue.

## Current state

- Every release has `"status": "media-pending"` and `"media": null`.
- Pages show a labelled cover placeholder and a "Video not yet available"
  notice. No `<video>` or `<iframe>` is rendered, so no broken players appear.
- Every page has `<meta name="robots" content="noindex,nofollow">`, and
  `_headers` also sends `X-Robots-Tag: noindex, nofollow` for `/music/*`.
- `/music/` is not linked from the site navigation and is not in `sitemap.xml`.

## Why the MP4s are not in git

Music videos are typically 50 MB to 500 MB each. Committing them would bloat the
repository and every clone and deploy, and git is not built for large binaries.
Host them on object storage or a CDN that supports HTTP range requests
(so viewers can seek) and serves `Content-Type: video/mp4`.

Recommended options, in order:

1. **YouTube** (the existing releases already use it). This is the simplest
   option, gives adaptive streaming, and costs nothing. Use `"type": "youtube"`.
2. **A video streaming service** (for example Mux, Bunny Stream or Cloudflare
   Stream). These give adaptive streaming and poster frames. Use the
   direct MP4 rendition URL they provide with `"type": "mp4"`.
3. **Object storage behind a CDN** (for example Cloudflare R2 or Amazon S3 with
   CloudFront) on a subdomain such as `media.xylyxstudios.com`. Upload
   web-optimised MP4 (H.264/AAC, `-movflags +faststart`) and use
   `"type": "mp4"`.

Before you put the URL in the manifest, check that it works:

```sh
curl -sI -H "Range: bytes=0-1" "https://media.example.com/releases/old-delhi-chai.mp4"
# Expect: HTTP 206, Content-Type: video/mp4, Accept-Ranges: bytes
```

Optional encode step for a direct MP4:

```sh
ffmpeg -i input.mp4 -c:v libx264 -crf 21 -preset slow -c:a aac -b:a 192k -movflags +faststart out.mp4
```

## Attaching media to a release

Edit the release in `music/releases.json`:

```jsonc
// Direct MP4 on your CDN
{
  "slug": "old-delhi-chai",
  "title": "Old Delhi Chai",
  "lang": "en",
  "status": "published",
  "poster": "https://media.example.com/releases/old-delhi-chai.jpg", // or "/assets/old-delhi-chai.webp"
  "description": "One or two factual sentences about the release.",
  "media": {
    "type": "mp4",
    "src": "https://media.example.com/releases/old-delhi-chai.mp4",
    "width": 1920, "height": 1080,
    "captions": [{ "src": "https://media.example.com/releases/old-delhi-chai.hi.vtt", "srclang": "hi", "label": "Hindi" }]
  }
}

// Or YouTube
"media": { "type": "youtube", "id": "XXXXXXXXXXX" }
```

Before publication, add the master-specific verified lyric record (or explicit reviewed instrumental declaration). The generator now requires lyric text, timing review, and caption evidence for published vocal releases. See [mandatory lyrics release standard](lyrics-release-policy.md) for manifest schema and destination checklist.

Then regenerate the pages:

```sh
node tools/test-lyrics.mjs          # validate lyrics gate and rendering
node tools/build-music.mjs --check   # validate only
node tools/build-music.mjs           # write music/**/index.html
```

The generator stops with an error if a release is `"published"` without valid
https media, so a release cannot go live with a broken player. Commit the
regenerated HTML together with the manifest change.

Cover art is optional. Small images (WebP, 1280x720) can go in `/assets/`.
Without one, a styled placeholder is shown.

## Going live (indexing)

Only do this when the release videos actually play on a deploy preview:

1. Set `"catalogue": { "indexable": true }` in `music/releases.json` and run the
   generator. Only pages with playable media switch to `index,follow`. The rest
   stay `noindex`.
2. Remove the `/music` blocks from `_headers`.
3. Add the URLs printed by the generator to `sitemap.xml`.
4. Optionally add a link to `/music/` in the site navigation or on `/works/`.
