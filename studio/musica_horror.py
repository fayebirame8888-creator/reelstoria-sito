import numpy as np, wave
R=44100; D=67.3; n=int(R*D); T=np.arange(n)/R; O=2.0
rng=np.random.default_rng(7)
mus=np.zeros(n)
def hz(m): return 440*2**((m-69)/12)
def add(t0,sig):
    a=int(t0*R); b=min(n,a+len(sig))
    if a<n: mus[a:b]+=sig[:b-a]
# --- music box: original minor lullaby, detuned & wobbly
bpm=66; beat=60/bpm
mel=[(69,1),(72,1),(76,1),(75,1),(74,2),(72,1),(71,1),(69,1),(68,2),(0,1),
     (69,1),(72,1),(76,1),(77,1),(76,2),(74,1),(72,1),(71,1),(70,2),(0,1)]
def mbox(m,dur,amp=0.09,detune=0.0):
    L=int((dur+1.5)*R); x=np.arange(L)/R
    f=hz(m)*(1+detune+0.004*np.sin(2*np.pi*0.7*x))
    ph=2*np.pi*np.cumsum(f)/R
    return amp*(np.sin(ph)+0.35*np.sin(2*ph)+0.12*np.sin(5.04*ph))*np.exp(-x*2.6)
t=O+0.0
while t<O+58.3:
    for m,d in mel:
        if t>=O+58.3: break
        if m and not (O+3.2<t<O+4.6):
            slow=1+0.25*max(0,(t-(O+45))/13)  # tape slows near the end
            add(t,mbox(m-12 if t>O+35 else m,d*beat,0.07,detune=-0.03*max(0,(t-(O+45))/13)))
        t+=d*beat*(1+0.2*max(0,(t-(O+45))/13))
# --- string pad (filtered saw, slow attack), dark chords
def saw(f,L):
    x=np.arange(L)/R; s=np.zeros(L)
    for k in range(1,9): s+=np.sin(2*np.pi*f*k*x*(1+0.002*np.sin(2*np.pi*5*x)))/k
    return s
chords=[[45,57,60,64],[41,57,60,65],[38,57,62,65],[40,56,59,64,70]]  # Am, F, Dm, E(+b9)
bar=4*beat; t=O+8.0; ci=0
while t<O+58.4:
    L=int(bar*1.15*R); x=np.arange(L)/R
    e=np.minimum(1,x/1.2)*np.minimum(1,(bar*1.15-x)/0.6)
    s=sum(saw(hz(m),L) for m in chords[ci%4])
    s=np.convolve(s,np.ones(18)/18,'same')
    lvl=0.018 if t<O+24 else (0.026 if t<O+45 else 0.034)
    add(t,s*e*lvl); t+=bar; ci+=1
# --- low piano tolls
def toll(m,amp=0.25):
    L=int(4*R); x=np.arange(L)/R; f=hz(m)
    return amp*(np.sin(2*np.pi*f*x)+0.5*np.sin(2*np.pi*2.01*f*x)+0.25*np.sin(2*np.pi*3.02*f*x))*np.exp(-x*1.1)
t=O+4.6
while t<O+58.4:
    add(t,toll(33)); add(t+0.02,toll(39,0.12))  # A + Eb tritone
    t+=2*bar if t<O+35 else bar
# --- pulse from 35s (ticking clock-like low pulse)
t=O+35.5
while t<O+58.4:
    L=int(0.12*R); x=np.arange(L)/R; add(t,0.08*np.sin(2*np.pi*110*x)*np.exp(-x*30)); t+=beat/2
# --- end card: last broken music-box phrase alone
for i,(m,d) in enumerate([(69,1),(72,1),(76,1),(75,3)]):
    add(O+60.6+i*0.9,mbox(m,d,0.08,detune=-0.05))
# stop dead at the scream moment for impact
a=int((O+58.45)*R);b=int((O+60.4)*R);mus[a:b]*=np.linspace(0.15,0.0,b-a)
# fade in
mus[:int(1.5*R)]*=np.linspace(0,1,int(1.5*R))
mus=np.tanh(mus*1.3)*0.8
w=wave.open('music.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
w.writeframes((mus*32000).astype('<i2').tobytes());w.close();print('ok',np.abs(mus).max())
