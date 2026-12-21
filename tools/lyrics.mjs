// Release-level lyrics guard and accessible static rendering.
// Only released, master-verified text belongs in the public website repository.
const LANG = /^[a-zA-Z]{2,3}(?:-[a-zA-Z0-9]{2,8})*$/;
const KINDS = new Set(["original", "transliteration", "translation"]);
const nonEmpty = value => typeof value === "string" && value.trim().length > 0;
const date = value => /^\d{4}-\d{2}-\d{2}$/.test(value ?? "") && !Number.isNaN(Date.parse(value));
const escape = value => String(value).replace(/[&<>"']/g, char => ({
  "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
})[char]);

export function validateLyrics(release) {
  const lyrics = release.lyrics;
  const errors = [];
  const add = message => errors.push(`${release.slug}: ${message}`);
  if (!lyrics) {
    if (release.status === "published") add("published releases require verified lyrics or an explicit instrumental declaration");
    return errors;
  }
  if (!["verified", "instrumental", "pending"].includes(lyrics.status)) {
    add("lyrics.status must be verified, instrumental or pending");
    return errors;
  }
  if (lyrics.status === "pending") {
    if (release.status === "published") add("pending lyrics block publication");
    return errors;
  }
  if (!nonEmpty(lyrics.master_id)) add("lyrics.master_id must identify the exact approved audio master");
  if (!date(lyrics.reviewed_on)) add("lyrics.reviewed_on must record the review date (YYYY-MM-DD)");
  if (lyrics.status === "instrumental") {
    if (lyrics.variants?.length) add("instrumental declaration must not contain vocal lyrics");
    return errors;
  }
  if (lyrics.timing_status !== "verified") add("lyrics.timing_status must be verified against the final master");
  if (!Array.isArray(lyrics.variants) || !lyrics.variants.length) {
    add("verified lyrics require at least one original-language variant");
    return errors;
  }
  const originals = lyrics.variants.filter(v => v?.kind === "original");
  if (originals.length !== 1 || lyrics.variants[0]?.kind !== "original") add("exactly one original variant must be the first lyrics variant");
  for (const v of lyrics.variants) {
    if (!v || !KINDS.has(v.kind) || !LANG.test(v.lang ?? "") || !nonEmpty(v.label) || !nonEmpty(v.text)) {
      add("every lyric variant requires kind, BCP 47 language tag, label and nonempty text");
    }
  }
  if (release.status === "published" && release.media?.type === "youtube" && release.media.captions_verified !== true) {
    add("published YouTube releases require media.captions_verified after checking the uploaded lyric captions");
  }
  if (release.status === "published" && release.media?.type === "mp4" && originals[0] &&
      !release.media.captions?.some(t => t.srclang === originals[0].lang)) {
    add("published direct MP4 releases require an original-language captions track");
  }
  return errors;
}

export function renderLyrics(release) {
  if (release.status !== "published" || release.lyrics?.status !== "verified") return "";
  const body = (v) => v.text.trim().replace(/\r\n?/g, "\n").split(/\n\s*\n/).map(stanza =>
    `<p class="m-lyrics-stanza" lang="${escape(v.lang)}" dir="auto">${escape(stanza.trim())}</p>`
  ).join("\n");
  const [original, ...others] = release.lyrics.variants;
  return `<section class="m-lyrics" aria-labelledby="lyrics-heading">
<h2 id="lyrics-heading">Lyrics</h2>
<div class="m-lyrics-version">
<h3>${escape(original.label)}</h3>
${body(original)}
</div>
${others.map(v => `<details class="m-lyrics-version"><summary>${escape(v.label)}</summary>
${body(v)}
</details>`).join("\n")}
</section>`;
}
