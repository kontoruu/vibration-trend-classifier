import json,os
e=os.getenv;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=json.load(open(I+'/'+f))
a=[(x,y) for x,y in zip(d['timestamps'],d['values']) if y>.15]
L='insufficient_data';o=None
if len(a)>=15 and a[-1][0]-a[0][0]>=14:
 ts,vs=zip(*a);N=len(vs);m=lambda x:sorted(x)[len(x)//2]
 w=sorted(vs);b=w[N//4];g=w[N//2];c=w[9*N//10]
 if c/b<1.18 and g/b<1.18:
  k=0
  while k<N and vs[-1-k]>1.3*b:k+=1
  if 2<=k<=5 and ts[-1]-(ts[-k-1]+ts[-k])/2<7:L='insufficient_data'
  else:L='no_change'
 else:
  T=b*min(1.25,(c/b)**.5);J=next((i for i in range(10,N-4) if m(vs[i:i+5])>T and m(vs[i:i+15])>T),N//2)
  p=vs[J:];q=max(1,len(p)//4);r=m(p[-q:])/m(p[:q]);o=ts[J]
  L='spike_recovery' if r<.8 else 'sustained_rise' if r>1.4 else 'step_stable'
json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-2]+'out','w'))
