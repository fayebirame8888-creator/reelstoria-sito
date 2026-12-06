import numpy as np, wave
R=44100; D=67.3; n=int(R*D); t=np.arange(n)/R
O=2.0
out=np.zeros(n); rng=np.random.default_rng(3)
def seg(t0,dur):
    a=int(max(0,t0)*R); b=min(n,int((t0+dur)*R)); return a,b
def lp(x,k):  # simple one-pole lowpass
    y=np.empty_like(x); acc=0.0
    for i in range(len(x)): acc+=k*(x[i]-acc); y[i]=acc
    return y
def env_ar(m,att,rel):
    e=np.ones(m); a=int(att*R); r=int(rel*R)
    if a>0: e[:a]=np.linspace(0,1,a)
    if r>0: e[-r:]*=np.linspace(1,0,r)
    return e
# 1. drone: beating low tones + rumble, ducked during "Silenzio"
dr=0.10*np.sin(2*np.pi*41*t)+0.08*np.sin(2*np.pi*43.3*t)+0.05*np.sin(2*np.pi*82.9*t+np.sin(2*np.pi*0.13*t)*2)
noise=rng.standard_normal(n)
rum=np.convolve(noise,np.ones(400)/400,mode='same')*0.9
drone=(dr+rum)*(0.7+0.3*np.sin(2*np.pi*0.07*t))
# intensity curve rises over the video
inten=np.interp(t,[0,2,O+35,O+58.5,O+60.3,D],[0.8,0.6,0.9,1.4,0.5,0.6])
drone*=inten
# silence gap
a,b=seg(O+3.25,1.25); drone[a:b]*=np.linspace(0.05,0.05,b-a)
out+=drone
# 2. dissonant high cluster swelling at reveals
cl=(np.sin(2*np.pi*1046*t)+np.sin(2*np.pi*1108*t)+np.sin(2*np.pi*987*t))*0.012
sw=np.zeros(n)
for c,d in [(O+11.5,4),(O+24.5,4),(O+45.2,7),(O+55,4)]:
    a,b=seg(c,d); sw[a:b]+=np.sin(np.linspace(0,np.pi,b-a))
out+=cl*sw
# 3. sub booms + reverse swells
def boom(c,amp=0.55):
    a,b=seg(c,1.6); x=np.arange(b-a)/R
    f=55*np.exp(-x*1.2)+28; ph=2*np.pi*np.cumsum(f)/R
    out[a:b]+=amp*np.sin(ph)*np.exp(-x*2.2)+0.15*noise[a:b]*np.exp(-x*9)
def rev(c,d=1.2,amp=0.25):
    a,b=seg(c-d,d); x=np.linspace(0,1,b-a)
    out[a:b]+=amp*lp(noise[a:b],0.08)*x**3*3
for c in [O+8.0,O+24.5,O+46.5,O+58.5]: rev(c)
for c in [O+8.0,O+11.5,O+22.9,O+24.5,O+34.2,O+41.4,O+46.5,O+52.0,O+58.5,0.05]: boom(c)
# 4. knocks muffled at start
for c in [O+0.05,O+0.45,O+0.85]:
    a,b=seg(c,0.25); x=np.arange(b-a)/R; out[a:b]+=0.35*np.sin(2*np.pi*75*x)*np.exp(-x*25)
# 5. paper slide
a,b=seg(O+5.6,1.3); out[a:b]+=0.08*np.convolve(noise[a:b],np.ones(8)/8,'same')*np.sin(np.linspace(0,np.pi,b-a))
# 6. camera shutter at photo
a,b=seg(O+8.0,0.12); out[a:b]+=0.3*noise[a:b]*np.exp(-np.arange(b-a)/R*40)
# 7. whisper-like filtered noise bursts
for c in [O+12.4,O+13.6,O+14.3]:
    a,b=seg(c,0.7); x=np.arange(b-a)/R; hp=noise[a:b]-np.convolve(noise[a:b],np.ones(6)/6,'same')
    out[a:b]+=0.10*hp*np.sin(np.pi*x/0.7)*(0.5+0.5*np.sin(2*np.pi*7*x))
# 8. light switch click + buzz
a,b=seg(O+15.9,0.05); out[a:b]+=0.4*noise[a:b]
a,b=seg(O+15.9,2.4); x=np.arange(b-a)/R; out[a:b]+=0.03*np.sign(np.sin(2*np.pi*100*x))*np.exp(-x*0.5)
# 9. phone vibration
for c in [O+18.4,O+18.9]:
    a,b=seg(c,0.35); x=np.arange(b-a)/R; out[a:b]+=0.25*np.sin(2*np.pi*150*x)*(np.sin(2*np.pi*25*x)>0)
# 10. creaks: wardrobe + steps
def creak(c,d,f0,amp=0.18):
    a,b=seg(c,d); x=np.arange(b-a)/R
    f=f0*(1+0.25*np.sin(2*np.pi*3*x))+rng.standard_normal(b-a)*20
    ph=2*np.pi*np.cumsum(f)/R; pulses=(np.sin(2*np.pi*38*x)>0.6)
    out[a:b]+=amp*np.sin(ph)*pulses*np.sin(np.pi*x/d)
creak(O+22.9,1.3,420)
for i,c in enumerate([O+35.6,O+36.5,O+37.4,O+38.3]): creak(c,0.45,300+i*40,0.2)
creak(O+39.2,1.6,260,0.2)
# 11. water drips
for i in range(10):
    c=O+24.6+i*0.4+rng.random()*0.2; a,b=seg(c,0.15); x=np.arange(b-a)/R
    out[a:b]+=0.12*np.sin(2*np.pi*(1400-4000*x)*x)*np.exp(-x*35)
# 12. rain
a,b=seg(O+27.8,3.1); x=np.linspace(0,1,b-a); out[a:b]+=0.10*(noise[a:b]-np.convolve(noise[a:b],np.ones(3)/3,'same'))*np.sin(np.pi*x)
for c in [O+28.6,O+29.9]: boom(c,0.3)
# 13. key jingle
for c in [O+31.8,O+32.0,O+32.15]:
    a,b=seg(c,0.3); x=np.arange(b-a)/R; out[a:b]+=0.07*(np.sin(2*np.pi*3200*x)+np.sin(2*np.pi*4700*x))*np.exp(-x*14)
# 14. heartbeat accelerating
tt=O+35.0; bpm=62
while tt<O+58.4:
    for off,amp in [(0,0.5),(0.16,0.35)]:
        a,b=seg(tt+off,0.18); x=np.arange(b-a)/R; out[a:b]+=amp*np.sin(2*np.pi*48*x)*np.exp(-x*22)
    bpm=min(140,bpm+2.2); tt+=60/bpm
# 15. red beacon beeps + distorted ringtone
for i in range(8):
    a,b=seg(O+41.6+i*0.52,0.08); x=np.arange(b-a)/R; out[a:b]+=0.05*np.sin(2*np.pi*1900*x)
for i in range(6):
    a,b=seg(O+46.5+i*0.9,0.55); x=np.arange(b-a)/R
    r=np.sin(2*np.pi*(440+(x*4%1>0.5)*110)*x)*(1+0.5*np.sin(2*np.pi*9*x)); out[a:b]+=0.12*np.tanh(3*r)*np.exp(-x*1.5)
# 16. static + glitch
for c,d in [(0,2.0),(O+58.5,1.8)]:
    a,b=seg(c,d); x=np.arange(b-a)/R; g=(np.sin(2*np.pi*13*x)>0)
    out[a:b]+=0.22*noise[a:b]*g*np.linspace(1,0.3,b-a)
# 17. final stinger: detuned scream-like cluster
a,b=seg(O+58.5,1.8); x=np.arange(b-a)/R
for f in [523,554,587,622]: out[a:b]+=0.05*np.sin(2*np.pi*f*x*(1+0.02*np.sin(2*np.pi*6*x)))*np.exp(-x*1.2)
# cut drone at end card for dead silence then low tone
a,b=seg(O+60.3,0.6); out[a:b]*=0.1
out=np.tanh(out*1.2)*0.85
w=wave.open('fx.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
w.writeframes((out*32000).astype('<i2').tobytes());w.close()
print('ok')
