import assert from "node:assert/strict";
import {validateLyrics, renderLyrics} from "./lyrics.mjs";

const base = {slug:"test-track",status:"published",media:{type:"youtube",id:"abcdefghijk",captions_verified:true}};
const verified = {
  status:"verified",master_id:"test-master",reviewed_on:"2026-12-22",timing_status:"verified",
  variants:[{kind:"original",lang:"ur",label:"Urdu",text:"یہ رات\nیہ دل\n\n&lt; <script>bad</script>"},
    {kind:"transliteration",lang:"ur-Latn",label:"Roman Urdu",text:"Yeh raat\nYeh dil"}]
};
assert.ok(validateLyrics(base).length);
assert.ok(validateLyrics({...base,lyrics:{status:"pending"}}).length);
assert.equal(validateLyrics({...base,status:"media-pending"}).length,0);
assert.equal(validateLyrics({...base,lyrics:verified}).length,0);
assert.ok(validateLyrics({...base,media:{type:"youtube"},lyrics:verified}).length);
assert.ok(validateLyrics({...base,media:{type:"mp4",captions:[]},lyrics:verified}).length);
assert.equal(validateLyrics({...base,media:{type:"mp4",captions:[{srclang:"ur"}]},lyrics:verified}).length,0);
assert.ok(validateLyrics({...base,lyrics:{...verified,timing_status:"draft"}}).length);
assert.ok(validateLyrics({...base,lyrics:{...verified,variants:[]}}).length);
assert.ok(validateLyrics({...base,lyrics:{...verified,variants:[null]}}).length);
const instrumental = {status:"instrumental",master_id:"test-master",reviewed_on:"2026-12-22"};
assert.equal(validateLyrics({...base,lyrics:instrumental}).length,0);
assert.equal(renderLyrics({...base,lyrics:instrumental}),"");
assert.equal(renderLyrics({...base,status:"media-pending",lyrics:verified}),"");
const html=renderLyrics({...base,lyrics:verified});
assert.match(html,/lang="ur" dir="auto"/);
assert.match(html,/<details class="m-lyrics-version">/);
assert.match(html,/&lt;script&gt;bad&lt;\/script&gt;/);
assert.doesNotMatch(html,/<script>/);
console.log("Lyrics gate and rendering: PASS");
