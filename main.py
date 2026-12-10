from bisect import*
import os
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
s='';i=1
while i<len(a):
 d=[];n=a[i];i+=1
 for x in a[i:i+n]:j=bisect_left(d,x);d[j:j+1]=x,
 i+=n;s+='\n'+str(len(d))
open(f'/output/{f[:-2]}out','w').write(s[1:])
