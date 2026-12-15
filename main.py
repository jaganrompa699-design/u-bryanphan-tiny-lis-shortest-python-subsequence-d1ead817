from glob import*
from bisect import*
f=glob('/input/*')[0]
a=[*map(int,open(f).read().split())][1:]
o=open('/output/'+f[7:-2]+'out','w')
while a:
 n=a[0];t=[]
 for x in a[1:n+1]:t[(j:=bisect(t,x-1)):j+1]=x,
 print(len(t),file=o);a=a[n+1:]