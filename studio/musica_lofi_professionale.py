import numpy as np, wave
R=44100; D=67.3; n=int(R*D); S=lambda u:1.2+u/1.03
rng=np.random.default_rng(8); out=np.zeros(n)
def put(t0,sig):
    a=int(t0*R); b=min(n,a+len(sig))
    if 0<=a<n: out[a:b]+=sig[:b-a]
def hz(m): return 440*2**((m-69)/12)
def ep(m,dur=1.4,amp=0.06):
    L=int(dur*R); x=np.arange(L)/R; f=hz(m)
    return amp*(np.sin(2*np.pi*f*x)+0.3*np.sin(2*np.pi*2*f*x)*np.exp(-x*4))*np.exp(-x*1.8)*(1+0.1*np.sin(2*np.pi*4*x))
def kick(a=0.18):
    L=int(0.2*R); x=np.arange(L)/R; return a*np.sin(2*np.pi*(90*np.exp(-x*25)+45)*x)*np.exp(-x*14)
def hat(a=0.02):
    L=int(0.04*R); return a*rng.standard_normal(L)*np.exp(-np.arange(L)/R*90)
def snap(a=0.06):
    L=int(0.12*R); x=np.arange(L)/R; return a*rng.standard_normal(L)*np.exp(-x*30)
bpm=82; b=60/bpm
prog=[[62,65,69,72],[67,71,74,77],[60,64,67,71],[57,60,64,67]]  # Dm9 G13 Cmaj7 Am7 (lo-fi)
t=0.0;bar=0
while t<D-1:
    ch=prog[bar%4]; chaos=S(8.5)<t<S(18.5); lvl=0.8
    for k,m in enumerate(ch): put(t+k*0.03,ep(m,3.0,0.035*lvl))
    put(t,ep(ch[0]-24,2.5,0.07))
    for k in range(4):
        tt=t+k*b
        if t>S(5.6):
            put(tt,kick(0.16 if k%2==0 else 0.0)); 
            if k%2==1: put(tt,snap(0.05))
            put(tt+b/2,hat(0.018)); 
        if chaos: put(tt+b*0.25,hat(0.03)); put(tt+b*0.75,hat(0.03))
    t+=4*b; bar+=1
# distraction sound cues
def tone(c,f,d,a=0.12,decay=8):
    L=int(d*R); x=np.arange(L)/R; put(c,a*np.sin(2*np.pi*f*x)*np.exp(-x*decay))
L=int(1.0*R); x=np.arange(L)/R; put(S(10.2),0.05*np.sign(np.sin(2*np.pi*60*x))*np.sin(np.pi*x))   # frigo
for k in range(3): tone(S(11.8)+k*0.12,2600+k*300,0.1,0.08,20)                                  # uccello
tone(S(13.5),1320,0.35,0.15,10); tone(S(13.6),880,0.35,0.12,10)                                   # notifica
L=int(1.2*R); x=np.arange(L)/R; put(S(14.6),0.04*np.sin(2*np.pi*(220+30*np.sin(2*np.pi*14*x))*x)*np.sin(np.pi*x/1.2))  # mosca
for c in [5.6,8.5,15.4,18.5,22.0,28.1,34.9,41.8,43.6,48.2,53.6,59.5,62.8]:
    L=int(0.3*R); xx=np.linspace(0,1,L); put(S(c)-0.15,0.08*np.convolve(rng.standard_normal(L),np.ones(5)/5,'same')*np.sin(np.pi*xx)**2)
for c in [1.9,16.6,18.8,19.6,25.0,25.9,27.1,42.4,49.9]:
    L=int(0.12*R); xx=np.arange(L)/R; put(S(c),0.12*np.sin(2*np.pi*(500+3000*xx)*xx)*np.exp(-xx*30))
out[:int(0.8*R)]*=np.linspace(0,1,int(0.8*R)); out[-int(1.5*R):]*=np.linspace(1,0,int(1.5*R))
out=np.tanh(out*1.3)*0.85
w=wave.open('music.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((out*32000).astype('<i2').tobytes());w.close();print('ok')
