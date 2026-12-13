import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()[1:]
w=open('/output/'+f[:-2]+'out','w').write
while t:
 R,C=map(int,t[:2]);C+=1
 g='#'.join(t[2:2+R])+'#'*C;t=t[2+R:]
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 w('%s\n'%d.get(g.index('E'),-1))