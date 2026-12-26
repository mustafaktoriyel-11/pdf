import numpy as np,wave,subprocess
R=44100;rng=np.random.default_rng(7)
def oku(a):
    w=wave.open(a+'.wav');return np.frombuffer(w.readframes(-1),np.int16)/32768.
def bant(n,a,b):
    S=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/R)
    m=1/(1+np.exp(-(f-a)/90))*1/(1+np.exp((f-b)/350));x=np.fft.irfft(S*m,n);return x/np.sqrt(np.mean(x**2))
def his(sure,tepe,a,b,db):
    n=int(sure*R);t=np.arange(n)/n;e=np.where(t<tepe,np.sin(np.pi/2*t/tepe)**2,np.cos(np.pi/2*(t-tepe)/(1-tepe))**2)
    return bant(n,a,b)*e*10**(db/20)
def tok(db,f=125):
    n=int(.22*R);t=np.arange(n)/R;x=np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*45))/45))*np.exp(-t*26)*(1-np.exp(-t*700))
    x+=.10*bant(n,300,1500)*np.exp(-t*90)*(1-np.exp(-t*900));x*=np.minimum(1,(n-np.arange(n))/(.05*R));return x/np.abs(x).max()*10**(db/20)
def kar(sure,*p):
    o=np.zeros(int(sure*R))
    for t,x in p:
        i=int(t*R);x=x[:len(o)-i];o[i:i+len(x)]+=x
    return o
Y={'ac':kar(1.28,(0,his(1.12,.40,1100,3600,-25)),(1.03,tok(-13))),'kapa':kar(1.08,(0,his(.86,.45,1000,3200,-25)),(.82,tok(-9,112)))}
for a,x in Y.items():
    assert np.abs(x).max()<.8
    w=wave.open(a+'2.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',a+'2.wav','-b:a','96k',a+'2.mp3'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',a+'2.mp3','-lavfi','showspectrumpic=s=900x300:legend=1:scale=log:stop=8000',a+'2.png'],check=True)
    # vuruş sayısı: alçak bant zarfındaki tepeler
    for ad,z in(('eski',oku(a)),('yeni',x)):
        S=np.fft.rfft(z);f=np.fft.rfftfreq(len(z),1/R);S[f>400]=0;v=np.abs(np.fft.irfft(S,len(z)));k=int(.012*R);v=np.convolve(v,np.ones(k)/k,'same')
        d=v[::220];print(a,ad,'vuruş',sum(d[i]>d[i-1] and d[i]>=d[i+1] and d[i]>.25*d.max() for i in range(1,len(d)-1)),'en yüksek %.2f'%np.abs(z).max())
