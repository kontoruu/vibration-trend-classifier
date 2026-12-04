import json,os,statistics as s
e=os.getenv;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=json.load(open(I+'/'+f))
a=[(x,y)for x,y in zip(*d.values())if y>.15]
D='insufficient_data';L=D;o=None
N=len(a)
if N>14 and a[-1][0]-a[0][0]>13:
 ts,vs=zip(*a);m=s.median
 w=sorted(vs);b,c=w[N//4],w[9*N//10]
 if c/b<1.18:
  k=0
  while k<N and vs[-1-k]>1.3*b:k+=1
  if 2<=k<=5 and ts[-1]-(ts[-k-1]+ts[-k])/2<7:L=D
  else:L='no_change'
 else:
  T=b*max(1.18,min(1.25,(c/b)**.5));J=next((i for i in range(10,N-4)if m(vs[i:i+5])>T),N//2)
  p=vs[J:];q=len(p)//4 or 1;r=m(p[-q:])/m(p[:q]);o=ts[J]
  L=['step_stable','spike_recovery','sustained_rise'][(r<.8)+2*(r>1.4)]
json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-2]+'out','w'))
