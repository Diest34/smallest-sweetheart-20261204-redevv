import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
def N(w):return w!='I'and w[0].isupper()
try:
 n=next(f for f in os.listdir('/input')if f.endswith('.in'));s=open('/input/'+n).read();o='/output/'+n[:-3]+'.out'
except Exception:
 s=sys.stdin.read();o=None
c=json.loads(s);m=c['message'];h=c['history']
w=set(x.lower()for x in W(m)if len(x)>2)
u=[x[6:]for x in h if x[:6]=='user: '];v=[x[11:]for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower()in w for x in W(l)):r+=[x for x in W(l)if N(x)and x not in r]
a=c['name']+', '+M[c['mood']]+'!'
if r:a+=' I remember '+' '.join(r)+'.'
if v:
 p=[x.lower()for x in W(v[-1])]
 while[x.lower()for x in W(a)]==p:a+=' again'
g=[x for x in W(m)if N(x)]
t=json.dumps({'reply':a,'remember':[' '.join(g)]if g else[]})
if o:open(o,'w').write(t+'\n')
else:print(t)
