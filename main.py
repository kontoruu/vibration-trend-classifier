import json,os
f=os.listdir('/input')[0];d=json.load(open('/input/'+f))
a=[(x,y)for x,y in zip(*d.values())if y>.15]
L='insufficient_data';o=None
N=len(a)
if N>14 and a[-1][0]>a[0][0]+13:
 ts,vs=zip(*a);m=lambda x:sorted(x)[len(x)//2]
 w=sorted(vs);b,g,c=w[N//4],w[N//2],w[-N//10]
 if c/b<1.18:L='no_change'
 else:
  T=b*max(1.18,min(1.25,(c/b)**.5));J=next((i for i in range(10,N-4)if m(vs[i:i+5])>T),N//2)
  o=ts[J]
  L='spike_recovery'if g/b<1.3 and c/b>1.4 else'sustained_rise'if c/g>1.4 else'step_stable'
json.dump({'label':L,'onset_time':o},open('/output/'+f[:-2]+'out','w'))
