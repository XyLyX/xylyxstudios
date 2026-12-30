# XYLYX Studios — YouTube catalogue audit
Date: 2026-12-30 (Dubai)

## Final closure update — 2026-12-30

**This section supersedes the earlier snapshot below.** Preserve the original findings as an audit trail, not an active task list.

- Final live catalogue: 102 public Music-category videos (84 standard videos and 18 Shorts), 12 playlists, one Ishq After Dark playlist.
- Originals expanded from 8 to 21, including all 13 formerly unassigned full-length releases listed in the historical audit below. The last four were completed in YouTube Studio and all 21 were verified in Studio and the connector. No standard video is now unassigned.
- Peat by Pollution was corrected from People & Blogs to Music.
- All 102 thumbnail images loaded and were visually reviewed on the public channel; no obvious cover defect requiring redesign was found. The approved collection-specific visual identity is frozen.
- YAADNAMA remains eight tracks; eight exact source-master hashes and 118 lyric cue intervals passed structural validation. Independent full-song auditory synchronization remains unverified, explicitly documented as an open QA exception.
- User approved shifting to audience growth. No additional deletion, reupload, paid generation, or modification to Hummm.

The authoritative closure, visual identity policy, QA exception and operating priorities are in [Production Freeze and Audience Growth Handover](PRODUCTION_FREEZE_AND_AUDIENCE_GROWTH_HANDOVER.md), commit `3c70816dc913f05b4e185c27fa4559c1042986b6`. The [canonical visualizer handover](RAABTA_VISUALIZER_PRODUCTION_HANDOVER.md) is cross-linked at commit `27f5aaa183d56fcfac6ddb5012221e031ad3389b`.

---

## Historical audit snapshot (before final corrections)

## Scope and evidence
Connected YouTube catalogue data returned through Windsor.ai (last-30-day query), deduplicated by video ID. This is a snapshot of returned records, not a guarantee that every historical channel upload is represented. Thumbnail URL presence is not visual confirmation of custom artwork. Shorts were classified by the #Shorts title marker.

## Results
- 102 unique video records: 84 full-length/title-unmarked releases and 18 title-marked Shorts.
- All 102 reported public; all have a title, description, thumbnail URL and Hummm link.
- No exact duplicate titles or descriptions. No description under 100 characters.
- 101 Music-category videos and one People & Blogs video.
- 12 distinct playlists represented; one Ishq After Dark playlist.
- YAADNAMA Volume I and Originals contain eight videos each. The eight published V3 visualizers are already in place; older replacement uploads were deleted by the owner.
- 13 full-length/title-unmarked releases are not assigned to a playlist; 18 title-marked Shorts are unassigned, intentionally left separate pending any Shorts-specific organization.

## Playlist counts in returned records
| Playlist | Videos |
|---|---:|
| Chhathi Maiya — Anjor Ke Yatra \| भोजपुरी छठ गीत | 13 |
| XYLYX Studios — Masala Noir: Indian Edition | 10 |
| XYLYX Studios — Regional Singles | 9 |
| XYLYX Studios — Ishq After Dark | 7 |
| XYLYX Studios — Masala Noir: Global Edition | 8 |
| XYLYX Studios — YAADNAMA \| Volume I | 8 |
| XYLYX Studios — Originals | 8 |
| XYLYX Studios — Hindi & Punjabi Romance | 7 |
| XYLYX Studios — Christmas Collection | 5 |
| XYLYX Studios — Midnight Jazz | 1 |
| XYLYX Studios — Urdu After Hours | 1 |
| XYLYX Studios — Christmas Dance Editions | 2 |

## Pending editorial organization
Recommended: assign the following independent releases to an appropriate playlist, after owner confirmation. Keep both Saare Wahem Gaad versions (audio and music video) distinct.

| Video | Video ID |
|---|---|
| Old Delhi Chai \| Official Audio \| XYLYX Studios | m-5czVl-feQ |
| Already Won — Feel-Good Funk Pop & R&B | xFaqF0TLQ58 |
| Feels Like Home With You — Romantic Afro House | 5ZZ0gSe4vJw |
| Pays for the Beer \| Official Audio \| XYLYX Studios | 8QwzMNXXhds |
| Still Inside the Blue \| Official Audio \| XYLYX Studios | oD55_hcWilw |
| Gustaakh — Midnight Cabaret (ग़ुस्ताख़) \| XYLYX Studios \| Official Audio | iVIfv3Oo_Ho |
| Khwahishon Ka Qaafila \| Official Audio \| XYLYX Studios | BQkTg_f5J0M |
| Kadak Chai — Ya Salaam \| Indian Afrobeats & Chill Groove | -wQ7gRX4Hm8 |
| Under the Desert Stars \| Official Audio \| XYLYX Studios | RThUTdOleTo |
| सारे वहम गाड़ \| Saare Wahem Gaad \| Official Music Video \| XYLYX Studios | YgakM9D9t_w |
| सारे वहम गाड़ \| Official Audio \| XYLYX Studios | AsqDnp-IsfI |
| Peat by Pollution \| Delhi Smog Satire (Official Audio) | Ekf4F988dWw |
| Jee Ke Dekho \| Official Audio \| XYLYX Studios | xXeulHkl2Eg |

Category exception: Peat by Pollution (Ekf4F988dWw) is listed as People & Blogs. Consider Music if the owner intends it to be classified alongside the music catalogue.

## Visualizer production checkpoint
Editable renderer, machine-readable alignment manifest, validation utilities and README recovered and committed at `production/youtube-visualizer/full-bleed/` (source checkpoint `5cc63ff6fad9a0bb8ae528ebd916de9e992c18b7`). Canonical handover updated at `docs/youtube-visualizer/RAABTA_VISUALIZER_PRODUCTION_HANDOVER.md` (checkpoint `b3fcbe9a2ac79cb8f1049102c68f9e2f63cfcc66`). All eight master file hashes matched, all 118 cue intervals passed structural checks, and fresh Raabta smoke render verified active and gap marker behavior. Existing alignment derived from stored Suno word timing. Independent full-song listening review remains unverified; do not represent the technical QA as an auditory sign-off.

## Change control
This metadata audit made no video, playlist, website or generation changes; no additional deletion, reupload or paid generation. Hummm is outside scope. Visual inspection and independent listening remain distinct from metadata/technical verification.
