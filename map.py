import re,html,subprocess,os
T=["One More Dance","Gimme that Groove!","Midnight Funk","Life is a Dream","Disco Ain't Old School","Funky Triplets","What About Action?","Island Beat","Cat Walk","Funkee Monkeee","Oh Lord","Karma"]
s=html.unescape(open('p1.html').read()+open('p2.html').read())
out=[]
for m in re.finditer(r'https://assets\.mixkit\.co/music/(\d+)/\d+\.mp3',s):
    win=s[max(0,m.start()-4000):m.end()+500]
    best=None;bp=-1
    for t in T:
        p=win.rfind(t)
        if p>bp: bp=p;best=t
    if best: out.append((best,m.group(1),m.group(0)))
seen={}
for t,i,u in out:
    seen.setdefault(t,(i,u))
os.makedirs('zene_uj',exist_ok=True)
with open('map.txt','w') as f:
    for t,(i,u) in seen.items():
        f.write(f"{t}|{i}\n"); fn='zene_uj/'+re.sub(r'[^a-z0-9]+','_',t.lower()).strip('_')+'.mp3'
        subprocess.run(['curl','-sL',u,'-o',fn])
print(open('map.txt').read())
