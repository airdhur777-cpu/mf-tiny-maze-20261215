import os
f=os.listdir('/input')[0]
t=iter(open('/input/'+f).read().split())
o=''
for _ in[0]*int(next(t)):
 R=int(next(t));W=int(next(t))+1
 g='#'*W+'#'.join(next(t)for _ in range(R))+'#'*(W+1)
 e=g.index('E');s={g.index('S')};v={*s};d=0
 while s and e not in s:s={y for x in s for y in(x-1,x+1,x-W,x+W)if g[y]!='#'}-v;v|=s;d+=1
 o+=f'{(d+1)*(e in s)-1}\n'
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-3]+'.out','w').write(o)
