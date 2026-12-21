# All-platform lyrics release checklist

Every vocal recording must have its own reviewed lyric revision tied to the lockfile/master SHA-256. This applies to new songs, old unpublished masters, legacy releases, remixes and alternate takes. Do not confuse a YouTube publication or DistroKid delivery with completion of the lyrics workflow.

1. **Intake:** reconcile Suno, the private master register, DistroKid/ISRCs and the YouTube catalogue; match recordings by exact IDs/checksums. Preserve all unpublished candidates privately; select the releases to deliver.
2. **Prepare:** retain source lyrics; review against the selected recording's sung words, repeats, ad-libs and timing. Save verified UTF-8 original lyrics, distributor plain text, SRT and WebVTT. Preserve native script; optionally add labeled transliteration/translation.
3. **Preflight:** fill in the private receipt below and run the preflight check. A genuine instrumental needs a reviewed declaration, not fabricated lyrics.
4. **Deliver:** upload SRT to YouTube Studio for the exact video cut, plain lyrics to the existing DistroKid release or new release after creation, and add verified original lyrics and captions to the site. Submit synced lyrics where the plan allows; obtain approval before paid extras. Never re-upload already-distributed audio merely to add lyrics.
5. **Verify:** record actual visible lyric/caption playback and the destination identifiers. Update the private receipt and run the completion check. Pending/submitted/approved is not equivalent to visible. A documented synced-lyrics limitation is allowed; unresolved plain lyrics, YouTube captions or website lyrics are not complete.
6. **Revisions:** any audio master change invalidates lyric and timing verification; any video recut requires new caption QA. Keep old receipts as history.

## Private receipt template

Copy this example into a private workspace, replace every null with reviewed evidence, and do not commit real release receipts, prerelease lyrics, unreleased audio, source IDs or account identifiers to the public repository. Use only destinations actually in the release plan; the default is all three. A track's full workflow is complete only when every planned destination is verified.

```json
{
  "title": null,
  "artist": "XylyX Studios",
  "master": {"id": null, "sha256": null},
  "targets": ["youtube", "distrokid", "website"],
  "lyrics": {
    "status": "draft",
    "master_id": null,
    "master_sha256": null,
    "revision": null,
    "reviewed_on": null,
    "language": null,
    "original_sha256": null,
    "distrokid_sha256": null,
    "timing_status": "draft",
    "srt_sha256": null,
    "vtt_sha256": null
  },
  "delivery": {
    "youtube": {"status": "pending", "master_id": null, "lyric_revision": null, "reference": null, "checked_on": null, "captions": "pending", "video_edition": null},
    "distrokid": {"status": "pending", "master_id": null, "lyric_revision": null, "reference": null, "checked_on": null, "plain": "pending", "synced": "pending", "synced_limitation": null},
    "website": {"status": "pending", "master_id": null, "lyric_revision": null, "reference": null, "checked_on": null, "original_lyrics": "pending", "captions": "pending"}
  }
}
```

```sh
node tools/check-release-readiness.mjs --preflight /private/receipt.json
node tools/check-release-readiness.mjs --complete /private/receipt.json
```

Use SHA-256 digests of the actual verified files. The checker validates the evidence fields and their consistency; it cannot independently listen to recordings, inspect platform accounts, or confirm that a claim of visibility is true. The studio operator must verify those facts before recording them. For website publication, also run the existing static site lyrics gate. See [mandatory lyrics release standard](lyrics-release-policy.md).

For each track in the existing private master register, maintain the receipt alongside its own source/audio/lyrics package; never publish the private register to the public site.
