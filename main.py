import os
from bisect import bisect_left as B
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());next(a);o=[]
for n in a:
 t=[]
 for _ in range(n):
  x=next(a);i=B(t,x);t[i:i+1]=[x]
 o+=len(t),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,o)))
