#!/usr/bin/env node
// Generates the static /music/ catalogue and release pages from music/releases.json.
// Usage: node tools/build-music.mjs        (writes files)
//        node tools/build-music.mjs --check (validates only, writes nothing)
//
// Rules enforced here (see docs/music-media.md):
// - A <video>/<iframe> player is rendered ONLY when status is "published" and media is valid.
// - "published" with missing or invalid media is a hard error: no broken players ship.
// - Every page is noindex unless catalogue.indexable is true AND the page has playable media.
// - Publication also requires lyrics verified for the exact master (or an explicit instrumental declaration).

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { validateLyrics, renderLyrics } from "./lyrics.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const manifestPath = join(root, "music", "releases.json");
const checkOnly = process.argv.includes("--check");
const SITE = "https://xylyxstudios.com";
const STATUSES = new Set(["media-pending", "published"]);

const manifest = JSON.parse(readFileSync(manifestPath, "utf8"));
const errors = [];
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const isHttps = (u) => { try { return new URL(u).protocol === "https:"; } catch { return false; } };

function validMedia(r) {
  const m = r.media;
  if (!m) return false;
  if (m.type === "mp4") {
    if (!isHttps(m.src)) { errors.push(`${r.slug}: media.src must be an absolute https URL`); return false; }
    for (const t of m.captions ?? []) {
      if (!isHttps(t.src) || !t.srclang || !t.label) { errors.push(`${r.slug}: each caption needs https src, srclang and label`); return false; }
    }
    return true;
  }
  if (m.type === "youtube") {
    if (!/^[A-Za-z0-9_-]{11}$/.test(m.id ?? "")) { errors.push(`${r.slug}: media.id must be an 11-character YouTube video id`); return false; }
    return true;
  }
  errors.push(`${r.slug}: media.type must be "mp4" or "youtube"`);
  return false;
}

const seen = new Set();
const releases = manifest.releases.map((r, i) => {
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(r.slug ?? "")) errors.push(`release #${i + 1}: invalid slug "${r.slug}"`);
  if (seen.has(r.slug)) errors.push(`duplicate slug "${r.slug}"`);
  seen.add(r.slug);
  if (!r.title) errors.push(`${r.slug}: title is required`);
  if (!STATUSES.has(r.status)) errors.push(`${r.slug}: status must be one of ${[...STATUSES].join(", ")}`);
  if (r.poster && !isHttps(r.poster) && !String(r.poster).startsWith("/assets/")) errors.push(`${r.slug}: poster must be https or /assets/...`);
  const mediaOk = r.media ? validMedia(r) : false;
  if (r.status === "published" && !mediaOk) errors.push(`${r.slug}: status "published" requires valid media`);
  errors.push(...validateLyrics(r));
  const playable = r.status === "published" && mediaOk;
  return { ...r, n: i + 1, playable, hue: Math.round((i * 360) / manifest.releases.length + 190) % 360 };
});

if (errors.length) {
  console.error("music/releases.json is invalid:\n  - " + errors.join("\n  - "));
  process.exit(1);
}

const indexable = (playable) => manifest.catalogue?.indexable === true && playable;
const num = (n) => String(n).padStart(2, "0");
const titleAttr = (r) => (r.lang && r.lang !== "en" ? ` lang="${esc(r.lang)}"` : "");

const head = ({ title, description, path, robots }) => `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(description)}">
<meta name="robots" content="${robots ? "index,follow" : "noindex,nofollow"}">
<link rel="canonical" href="${SITE}${path}">
<link rel="icon" href="/assets/logo.webp">
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/music/music.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="shell top"><a class="brand" href="/"><img src="/assets/logo.webp" width="96" height="96" alt="">XyLyX <span>STUDIOS</span></a><nav aria-label="Main navigation"><a href="/works/">Works</a><a href="/visuals/">Visuals</a><a href="/press/">Press</a><a href="/contact/">Contact</a></nav></header>
`;
const foot = `<footer class="shell footer"><span>© XyLyX Studios</span><a href="/links/">Studio links</a></footer>
</body>
</html>
`;

const statusBadge = (r) => r.playable
  ? `<span class="m-status is-live">Now playing</span>`
  : `<span class="m-status">Unpublished · media pending</span>`;

const cover = (r, { large = false } = {}) => r.poster
  ? `<img class="m-cover" src="${esc(r.poster)}" width="1280" height="720" alt="Cover artwork for ${esc(r.title)}"${large ? ' fetchpriority="high"' : ' loading="lazy"'}>`
  : `<div class="m-cover m-placeholder" style="--h:${r.hue}" role="img" aria-label="Cover artwork pending for ${esc(r.title)}"><span class="m-ph-num" aria-hidden="true">${num(r.n)}</span><span class="m-ph-title" aria-hidden="true"${titleAttr(r)}>${esc(r.title)}</span><span class="m-ph-tag" aria-hidden="true">ARTWORK PENDING</span></div>`;

function player(r) {
  const label = `${r.title} music video`;
  if (!r.playable) {
    return `<div class="m-player-pending" role="status">
<p class="m-pending-title">Video not yet available</p>
<p>The music video for <strong${titleAttr(r)}>${esc(r.title)}</strong> has not been published on this site yet. This page will show a playable video once the release goes live.</p>
</div>`;
  }
  const m = r.media;
  if (m.type === "youtube") {
    return `<iframe class="release-player" width="1280" height="720" title="${esc(label)} on YouTube" loading="lazy" src="https://www.youtube-nocookie.com/embed/${esc(m.id)}" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
<p><a href="https://youtu.be/${esc(m.id)}">Open the video on YouTube</a></p>`;
  }
  const tracks = (m.captions ?? []).map((t, i) => `<track kind="captions" src="${esc(t.src)}" srclang="${esc(t.srclang)}" label="${esc(t.label)}"${i === 0 ? " default" : ""}>`).join("");
  return `<video class="release-player m-video" controls playsinline preload="metadata" width="${Number(m.width) || 1280}" height="${Number(m.height) || 720}"${r.poster ? ` poster="${esc(r.poster)}"` : ""} aria-label="${esc(label)}"><source src="${esc(m.src)}" type="video/mp4">${tracks}<p>Your browser cannot play this video. <a href="${esc(m.src)}">Download the MP4</a>.</p></video>`;
}

function catalogue() {
  const anyPlayable = releases.some((r) => r.playable);
  const pending = releases.filter((r) => !r.playable).length;
  const cards = releases.map((r) => `<li class="m-card">
<a class="m-card-link" href="/music/${r.slug}/">${cover(r)}<span class="m-card-body"><span class="eyebrow">${num(r.n)} / MUSIC VIDEO</span><span class="m-card-title"${titleAttr(r)}>${esc(r.title)}</span>${statusBadge(r)}</span></a>
</li>`).join("\n");
  return head({
    title: `${manifest.catalogue?.title ?? "Music Videos"} | XyLyX Studios`,
    description: "Music video releases from XyLyX Studios.",
    path: "/music/",
    robots: indexable(anyPlayable),
  }) + `<main id="main" class="shell subpage">
<p class="eyebrow"><i></i> THE MUSIC VIDEO CATALOGUE</p>
<h1>${esc(manifest.catalogue?.title ?? "Music Videos")}</h1>
<p class="lead">${releases.length} music video releases from XyLyX Studios.</p>
${pending ? `<p class="m-notice" role="note">${pending === releases.length ? "These releases are unpublished. Their videos are not on this site yet." : `${pending} of ${releases.length} releases are unpublished, so their videos are not on this site yet.`}</p>` : ""}
<ul class="m-grid" aria-label="Music video releases">
${cards}
</ul>
</main>
` + foot;
}

function releasePage(r, i) {
  const prev = releases[i - 1], next = releases[i + 1];
  const pager = `<nav class="m-pager" aria-label="More releases">${prev ? `<a href="/music/${prev.slug}/"><span aria-hidden="true">←</span> <span class="m-pager-label">Previous</span> <span${titleAttr(prev)}>${esc(prev.title)}</span></a>` : "<span></span>"}${next ? `<a href="/music/${next.slug}/"><span class="m-pager-label">Next</span> <span${titleAttr(next)}>${esc(next.title)}</span> <span aria-hidden="true">→</span></a>` : ""}</nav>`;
  const desc = r.description || `${r.title}, a music video release from XyLyX Studios.`;
  return head({
    title: `${r.title} | Music Video | XyLyX Studios`,
    description: desc,
    path: `/music/${r.slug}/`,
    robots: indexable(r.playable),
  }) + `<main id="main" class="shell subpage">
<p class="m-crumb"><a href="/music/">← All music videos</a></p>
<section class="hero m-hero" aria-labelledby="song-title">
<div>
<p class="eyebrow">${num(r.n)} / MUSIC VIDEO</p>
<h1 id="song-title"${titleAttr(r)}>${esc(r.title)}</h1>
${statusBadge(r)}
${r.description ? `<p class="lead">${esc(r.description)}</p>` : ""}
</div>
<div class="hero-art">${cover(r, { large: true })}</div>
</section>
<section class="media-section" aria-labelledby="watch">
<h2 id="watch">Watch the music video</h2>
${player(r)}
</section>
${renderLyrics(r)}
${pager}
</main>
` + foot;
}

const outputs = [[join(root, "music", "index.html"), catalogue()]];
releases.forEach((r, i) => outputs.push([join(root, "music", r.slug, "index.html"), releasePage(r, i)]));

if (checkOnly) {
  console.log(`OK: ${releases.length} releases, ${releases.filter((r) => r.playable).length} playable.`);
  process.exit(0);
}
for (const [file, html] of outputs) {
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, html);
}
console.log(`Wrote ${outputs.length} pages. Playable: ${releases.filter((r) => r.playable).length}/${releases.length}.`);
const live = releases.filter((r) => indexable(r.playable));
if (live.length) console.log("Indexable pages (add to sitemap.xml):\n" + live.map((r) => `  ${SITE}/music/${r.slug}/`).join("\n"));
