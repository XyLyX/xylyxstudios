import json,csv,pathlib as P
R=P.Path('nye2027/final');m=json.loads((R/'Source/manifest.json').read_text())
tags=['New Year 2027','MIDNIGHT 2027','XYLYX Studios','Navvyn','EDM 2027','dance music 2027','club music 2027','New Year party music','UK dance music','USA dance music','London nightlife','New York nightlife','electronic dance music','house music','club mix']
rows=[]
for item in m:
 title=f"{item['title']} — {item['subtitle']} | XYLYX Studios"
 desc=f"{item['description']}\n\n{item['highlights']}.\n\nMIDNIGHT 2027 — The Party Never Ends\nOriginal music from XYLYX Studios. Songwriter: Navvyn.\nA club-night soundtrack for dance floors from London to New York and beyond.\n"
 if item['id']=='06':
  desc+="\nTracklist / chapters\n"+'\n'.join(f"{round(s['start'])//60:02d}:{round(s['start'])%60:02d} {s['title']}" for s in item['mix_sections'])+'\n'
 desc+="\nSubscribe for original dance music and the full MIDNIGHT 2027 collection.\n\n#Midnight2027 #EDM #DanceMusic #ClubMusic #XYLYXStudios"
 row={'video_title':title,'description':desc,'tags':', '.join([item['title'],item['subtitle']]+tags),'category':'Music','language':'English','audience':'Not made for kids','playlist':'MIDNIGHT 2027 — The Party Never Ends; Originals','pinned_comment':'The party never ends. Which track or drop is your favourite? Explore the MIDNIGHT 2027 collection on XYLYX Studios.','thumbnail':item['id']+'_'+item['title'].replace(' ','_')+'.jpg','geographic_positioning':'UK & USA audiences (no false recording location)'}
 rows.append(row)
with (R/'Source/YouTube_Metadata.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
