# Apply dates corrected by looking at each survey sheet (wide/redate.json).
import json
S=json.load(open('site/streets.json'));n=0
for name,old,new,(x0,y0,x1,y1) in json.load(open('wide/redate.json')):
    for r in S:
        if r[0]==name and old<=r[1]<new and (len(r)<5 or r[4]==0) and all(x0<=x<=x1 and y0<=y<=y1 for x,y in zip(r[3][::2],r[3][1::2])):
            r[1]=new;r[2]=0 if new==14 else 1;n+=1
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
print('redated after review',n)
