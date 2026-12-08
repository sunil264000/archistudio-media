import numpy as np, wave, subprocess, sys
SR = 44100; T = 63.0; n = int(T*SR); t = np.arange(n)/SR
rng = np.random.default_rng(11)
vo = subprocess.run(["ffmpeg","-loglevel","error","-i","/mnt/user-data/uploads/Videos/ArchiReels/src/ep01_vo.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
vo = np.frombuffer(vo, np.float32); V = np.zeros(n); V[:min(n,len(vo))] = vo[:n]
# cinematic bed: D minor drone + soft pulse, 84 bpm
M = np.zeros(n)
def pad(f0, start, L, g):
    i=int(start*SR); k=np.arange(int(L*SR))/SR
    s=sum(np.sin(2*np.pi*f*k + 0.3*np.sin(2*np.pi*0.2*k)) for f in (f0, f0*1.5, f0*2, f0*2.52))*g
    s*=np.minimum(1,k/1.5)*np.minimum(1,(L-k)/1.5); j=min(n,i+len(s)); M[i:j]+=s[:j-i]
prog=[73.42,58.27,65.41,55.0]
for b in range(0, 9): pad(prog[b%4], b*7.0, 8.5, 0.05)
beat=60/84
for i in range(int(T/beat)):
    tt=i*beat
    if tt<4.3: continue
    k=np.arange(int(0.4*SR))/SR; kick=np.sin(2*np.pi*(45+60*np.exp(-k/0.04))*k)*np.exp(-k/0.18)*0.22
    s=int(tt*SR); j=min(n,s+len(kick)); M[s:j]+=kick[:j-s]
    if i%2: 
        h=rng.normal(0,1,int(0.05*SR))*np.exp(-np.arange(int(0.05*SR))/SR/0.01)*0.03; j=min(n,s+len(h)); M[s:j]+=h[:j-s]
# sfx
S=np.zeros(n)
def add(at, sig, g=1):
    i=int(at*SR); j=min(n,i+len(sig)); S[i:j]+=sig[:j-i]*g
def whoosh(L=0.7, up=True):
    s=rng.normal(0,1,int(L*SR)); s=np.convolve(s,np.ones(40)/40,'same'); k=np.arange(len(s))/SR
    return s*np.sin(np.pi*k/L)**2*0.9
def boom():
    k=np.arange(int(1.6*SR))/SR; return np.sin(2*np.pi*(38+40*np.exp(-k/0.08))*k)*np.exp(-k/0.5)*0.6
def pop():
    k=np.arange(int(0.12*SR))/SR; return np.sin(2*np.pi*(900+500*np.exp(-k/0.02))*k)*np.exp(-k/0.03)*0.25
add(0.0, boom()); add(4.0, whoosh(1.0), 0.9); add(7.9, whoosh(0.6), 0.8); add(26.9, whoosh(0.6), 0.8); add(58.2, whoosh(0.8), 0.7); add(58.5, boom(), 0.8)
for at in [1.9, 8.9, 10.3, 17.7, 20.44, 21.32, 22.2, 23.08, 29.0, 30.9, 35.8]: add(at, pop())
for i in range(4): add(25.4+i*0.25, pop(), 1.4)
for at in [18.2, 36.0, 40.0, 49.7, 53.3]: add(at-0.15, whoosh(0.45), 0.5)
# duck music under voice
envv=np.convolve(np.abs(V), np.ones(4410)/4410, 'same'); duck=np.where(envv>0.01, 0.35, 1.0)
duck=np.convolve(duck, np.ones(8820)/8820, 'same')
M*=duck; fade=t>T-1.5; M[fade]*=(T-t[fade])/1.5
mix = V*1.0 + M*0.9 + S*0.8
mix/=np.abs(mix).max()/0.95
with wave.open('/home/claude/ep01/out/mix.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix,mix],1)*32767).astype(np.int16).tobytes())
print('ok')
