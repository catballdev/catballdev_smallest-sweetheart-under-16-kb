import json,os,re
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
L=lambda s:W(s.lower())
S='yay glad hug sorry nap rest safe calm vent rant hype eager alone visit game quest'.split()
I,O=(os.getenv(f'MAKEFUN_{k}_DIR','/'+k.lower())for k in('INPUT','OUTPUT'))
for f in os.listdir(I):
 if'.in'==f[-3:]:
  n,o,H,m=json.load(open(f'{I}/{f}','rb')).values();w={x for x in L(m)if x[2:]};R=set();p=[]
  for h in H:
   v=L(h)[1:]
   if'c'==h[0]:p=v
   elif w&{*v}:R|={*N(h)}
  i='hstxgelb'.find(o[2*('a'==o[0])])*2;u=lambda k:f"{n}, {S[i+k]}!"+' '.join(['',*sorted(R)]);json.dump({'reply':u(L(u(0))==p),'remember':sorted({*N(m)})},open(f'{O}/{f[:-2]}out','w'))
