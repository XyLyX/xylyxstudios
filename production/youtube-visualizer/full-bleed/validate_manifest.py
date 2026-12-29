"""Validate archive source identity and lyric cue behavior before rendering."""
import argparse
import hashlib
import json
from pathlib import Path
from render_full_bleed import active_at

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("masters", type=Path)
    args = parser.parse_args()
    records = json.loads(args.manifest.read_text(encoding="utf-8"))
    count = 0
    for name, record in records.items():
        master = args.masters / record["archive_source_file"]
        digest = hashlib.sha256(master.read_bytes()).hexdigest()
        if digest != record["archive_source_sha256"]:
            raise ValueError(f"{name}: master hash mismatch")
        cues = record["lyrics"]
        last = 0.0
        for i, cue in enumerate(cues):
            s, e = cue["start"], cue["end"]
            if not (last <= s < e <= record["master_duration"]):
                raise ValueError(f"{name}: invalid cue {i}")
            if active_at(cues, s) != (i, True):
                raise ValueError(f"{name}: incorrect onset at cue {i}")
            if i and s > last and active_at(cues, (last+s)/2)[1]:
                raise ValueError(f"{name}: active marker in lyric gap")
            if (i == len(cues)-1 or cues[i+1]["start"] > e) and active_at(cues, e)[1]:
                raise ValueError(f"{name}: active marker after cue end")
            last = e
        count += len(cues)
        print(f"{name}: {len(cues)} cues and master hash verified")
    print(f"PASS: {len(records)} tracks, {count} cues.")

if __name__ == "__main__":
    main()
