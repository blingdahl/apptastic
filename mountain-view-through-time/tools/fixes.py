# Street dates corrected by eye against the survey sheets; run after streets.py/build.py
import json
FIX={'Phyllis Avenue':11,'Katie Court':11,'East Meadow Circle':11,'Border Hill Drive':11,'Maude Avenue':11,'South Alta Lane':11,'North Alta Lane':11,
     'Beverly Street':11,'Live Oak Lane':11,'Craig Court':11,'Gabilan Avenue':12,'Birch Hill Way':12,'Dori Lane':10}
r=json.load(open('site/streets.json'))
n=0
for s in r:
    if s[0] in FIX and s[1]>FIX[s[0]] and len(s)<5: s[1],s[2]=FIX[s[0]],1; n+=1
json.dump(r,open('site/streets.json','w'),separators=(',',':'))
print(n,'pieces corrected')
