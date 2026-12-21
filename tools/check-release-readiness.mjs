import { readFileSync } from "node:fs";
import assert from "node:assert/strict";

// Private release receipts are never committed to the public website repo.
const destinations = ["youtube", "distrokid", "website"];
const filled = v => typeof v === "string" && v.trim().length > 0;
const sha256 = v => typeof v === "string" && /^[a-f0-9]{64}$/i.test(v);
const date = v => typeof v === "string" && /^\d{4}-\d{2}-\d{2}$/.test(v) && !Number.isNaN(Date.parse(v));
const lang = v => typeof v === "string" && /^[a-zA-Z]{2,3}(?:-[a-zA-Z0-9]{2,8})*$/.test(v);
export function validateReleaseReceipt(r, complete = false) {
  const errors = [];
  const need = (ok, msg) => { if (!ok) errors.push(msg); };
  if (!r || typeof r !== "object" || Array.isArray(r)) return ["Expected one release receipt object"];
  const m = r.master ?? {}, l = r.lyrics ?? {};
  need(r.artist === "XylyX Studios", "artist must match existing distribution identity");
  need(filled(r.title), "release title required");
  need(filled(m.id) && sha256(m.sha256), "exact master ID and SHA-256 required");
  const targets = Array.isArray(r.targets) ? r.targets : [];
  need(targets.length > 0 && new Set(targets).size === targets.length && targets.every(t => destinations.includes(t)), "targets must be unique: youtube, distrokid, website");
  need(l.status === "verified" || l.status === "instrumental", "lyrics must be verified as sung, or explicitly reviewed instrumental");
  need(l.master_id === m.id && filled(m.id) && l.master_sha256 === m.sha256 && sha256(m.sha256), "lyrics must match the exact master ID and checksum");
  need(filled(l.revision) && date(l.reviewed_on), "lyrics revision and review date required");
  if (l.status === "verified") {
    need(lang(l.language), "original-language tag required");
    need(sha256(l.original_sha256) && sha256(l.distrokid_sha256), "verified original and distributor plain-text file checksums required");
    need(l.timing_status === "verified" && sha256(l.srt_sha256) && sha256(l.vtt_sha256), "verified SRT and WebVTT checksums required");
  }
  if (!complete) return errors;
  for (const target of targets) {
    const p = r.delivery?.[target] ?? {};
    need(p.status === "visible-verified", target + ": independently confirm the release is visible");
    need(p.master_id === m.id && filled(m.id) && p.lyric_revision === l.revision && filled(l.revision), target + ": receipt must match the master and lyric revision");
    need(filled(p.reference) && date(p.checked_on), target + ": public URL/track/video identifier and verification date required");
    if (l.status !== "verified") continue;
    if (target === "youtube") {
      need(p.captions === "visible-verified" && filled(p.video_edition), "YouTube: check published timed captions against the exact video edition");
    } else if (target === "distrokid") {
      need(p.plain === "visible-verified", "DistroKid: distinguish submission/approval from visible plain lyrics");
      need(p.synced === "visible-verified" || (p.synced === "unavailable-documented" && filled(p.synced_limitation)), "DistroKid: verify synced lyrics or document a platform/plan limitation");
    } else if (target === "website") {
      need(p.original_lyrics === "visible-verified" && p.captions === "visible-verified", "website: check original lyrics and timed caption playback");
    }
  }
  return errors;
}
function selfTest() {
  const hash = "a".repeat(64);
  const r = {title:"Fictional Test",artist:"XylyX Studios",master:{id:"dummy",sha256:hash},targets:destinations,
    lyrics:{status:"verified",master_id:"dummy",master_sha256:hash,reviewed_on:"2026-12-22",revision:"r1",language:"hi",original_sha256:hash,distrokid_sha256:hash,timing_status:"verified",srt_sha256:hash,vtt_sha256:hash}};
  assert.deepEqual(validateReleaseReceipt(r), []);
  assert.ok(validateReleaseReceipt(r,true).length);
  assert.ok(validateReleaseReceipt({...r,lyrics:{...r.lyrics,status:"draft"}}).length);
  assert.ok(validateReleaseReceipt({...r,master:{...r.master,id:"another-take"}}).length);
  assert.ok(validateReleaseReceipt({...r,lyrics:{...r.lyrics,master_sha256:"b".repeat(64)}}).length);
  const base = {status:"visible-verified",master_id:"dummy",lyric_revision:"r1",reference:"fictional-id",checked_on:"2026-12-22"};
  r.delivery = {youtube:{...base,captions:"visible-verified",video_edition:"dummy-video-cut"},
    distrokid:{...base,plain:"visible-verified",synced:"unavailable-documented",synced_limitation:"plan does not support this destination"},
    website:{...base,original_lyrics:"visible-verified",captions:"visible-verified"}};
  assert.deepEqual(validateReleaseReceipt(r,true), []);
  assert.ok(validateReleaseReceipt({...r,delivery:{...r.delivery,distrokid:{...r.delivery.distrokid,plain:"submitted"}}},true).length);
  assert.ok(validateReleaseReceipt({...r,delivery:{...r.delivery,youtube:{...r.delivery.youtube,lyric_revision:"r0"}}},true).length);
  assert.ok(validateReleaseReceipt({...r,targets:["youtube","youtube"]}).length);
  assert.deepEqual(validateReleaseReceipt({...r,lyrics:{status:"instrumental",master_id:"dummy",master_sha256:hash,reviewed_on:"2026-12-22",revision:"i1"}}),[]);
  console.log("Cross-platform release receipt validation: PASS");
}
if (process.argv[2] === "--self-test") selfTest();
else if (process.argv[1]?.endsWith("check-release-readiness.mjs")) {
  const [mode, path] = process.argv.slice(2);
  if (!["--preflight","--complete"].includes(mode) || !path) {
    console.error("Usage: node tools/check-release-readiness.mjs --preflight|--complete /private/receipt.json");
    process.exitCode = 2;
  } else {
    try {
      const errors = validateReleaseReceipt(JSON.parse(readFileSync(path,"utf8")), mode === "--complete");
      if (errors.length) { console.error(errors.join("\n")); process.exitCode = 1; }
      else console.log(mode === "--complete" ? "Receipt complete: recorded evidence passes checks" : "Preflight receipt passes checks");
    } catch (error) { console.error(error.message); process.exitCode = 1; }
  }
}
