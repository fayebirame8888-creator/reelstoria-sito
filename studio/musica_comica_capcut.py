import numpy as np, wave, json, re
R=44100; D=67.3; n=int(R*D); T=np.arange(n)/R; O=1.5
rng=np.random.default_rng(5)
mus=np.zeros(n); fx=np.zeros(n)
def hz(m): return 440*2**((m-69)/12)
def put(buf,t0,sig):
    a=int(t0*R); b=min(n,a+len(sig))
    if 0<=a<n: buf[a:b]+=sig[:b-a]
def pluck(m,dur=0.35,amp=0.12):
    L=int(dur*R); x=np.arange(L)/R; f=hz(m)
    return amp*(np.sin(2*np.pi*f*x)+0.4*np.sin(4*np.pi*f*x)+0.15*np.sin(6*np.pi*f*x))*np.exp(-x*9)
def bass(m,dur=0.3,amp=0.22):
    L=int(dur*R); x=np.arange(L)/R; f=hz(m)
    s=np.sin(2*np.pi*f*x)+0.3*np.sign(np.sin(2*np.pi*f*x))*0.3
    return amp*s*np.exp(-x*6)
def hat(amp=0.03):
    L=int(0.05*R); return amp*rng.standard_normal(L)*np.exp(-np.arange(L)/R*80)
def kick(amp=0.3):
    L=int(0.25*R); x=np.arange(L)/R; return amp*np.sin(2*np.pi*(120*np.exp(-x*25)+45)*x)*np.exp(-x*12)
bpm=128; b=60/bpm
# original playful melody (C major), 2 bars repeating with variation
mel=[72,None,76,79, 77,76,74,None, 72,74,76,72, 71,None,67,None, 72,None,76,79, 81,79,77,76, 74,76,74,71, 72,None,None,None]
prog=[(48,55),(48,55),(53,60),(55,62),(48,55),(53,60),(55,62),(48,55)]
def section(t0,t1,amp=1.0,with_mel=True):
    t=t0;i=0
    while t<t1:
        bar=(i//8)%len(prog); root,fifth=prog[bar]
        put(mus,t,bass(root if i%2==0 else fifth,amp=0.2*amp))
        if i%2==0: put(mus,t,kick(0.22*amp))
        put(mus,t+b/2,hat(0.025*amp))
        m=mel[i%len(mel)]
        if with_mel and m: put(mus,t,pluck(m,amp=0.10*amp))
        if i%4==2: put(mus,t,pluck(prog[bar][0]+24,0.2,0.05*amp)); put(mus,t,pluck(prog[bar][0]+28,0.2,0.05*amp))
        t+=b;i+=1
V=lambda x:O+x
section(0.0,V(43.7),1.0)
# drumroll before result
t=V(43.8)
while t<V(45.35):
    L=int(0.03*R); put(fx,t,0.08*rng.standard_normal(L)*np.exp(-np.arange(L)/R*60)); t+=0.035
# sad trombone wah-wah at "pochissimi"
for k,m in enumerate([62,61,60,59]):
    L=int((0.35 if k<3 else 0.9)*R); x=np.arange(L)/R; f=hz(m)*(1+0.03*np.sin(2*np.pi*6*x)*(k==3))
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*0.5+np.sin(2*np.pi*np.cumsum(f)/R)*0.5
    put(mus,V(45.4)+k*0.38,0.09*np.convolve(s,np.ones(12)/12,'same')*np.minimum(1,x*20)*np.exp(-x*1.2))
section(V(47.3),V(53.7),0.8)
# fanfare + faster march at victory
for k,(m) in enumerate([60,64,67,72]):
    put(mus,V(53.8)+k*0.12,pluck(m,0.6,0.14)); put(mus,V(53.8)+k*0.12,pluck(m+12,0.6,0.06))
bpm=150; b=60/bpm
section(V(54.4),67.2,1.1)
mus[int(66.4*R):]*=np.linspace(1,0,n-int(66.4*R))
# FX: whoosh at cuts, pops at emojis/stamps
cuts=[0,6.7,7.8,11.2,14.2,16.7,21.6,22.8,26.6,31.8,35.6,40.8,43.8,45.4,47.3,51.5,53.8]
for c in cuts:
    L=int(0.3*R); x=np.linspace(0,1,L); nz=rng.standard_normal(L)
    put(fx,V(c)-0.15,0.12*np.convolve(nz,np.ones(5)/5,'same')*np.sin(np.pi*x)**2)
pops=[2.6,5.6,6.9,8.9,11.4,15.0,18.8,19.8,21.6,21.8,22.9,28.6,28.9,29.4,32.6,34.9,39.6,41.8,45.6,50.6,51.6,54.5,56.7,0-1.4]
for c in pops:
    L=int(0.12*R); x=np.arange(L)/R; put(fx,V(c),0.18*np.sin(2*np.pi*(500+3000*x)*x)*np.exp(-x*30))
# boing for emus running
for c in [9.5,25.0,29.3,38.9]:
    L=int(0.5*R); x=np.arange(L)/R; put(fx,V(c),0.1*np.sin(2*np.pi*(180+120*np.sin(2*np.pi*12*x))*x)*np.exp(-x*5))
# impact stamps
for c in [5.6,45.4,54.5,-1.5]:
    put(fx,V(c),kick(0.4))
out=np.tanh((mus*1.0+fx)*1.3)*0.85
w=wave.open('music.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((out*32000).astype('<i2').tobytes());w.close();print('ok')
