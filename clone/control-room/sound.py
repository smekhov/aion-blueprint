"""Звук: 120 ударов в минуту, вердикт всегда в долю -> mix.wav"""
import numpy as np,wave
SR=48000;D=19;n=D*SR;o=np.zeros((n,2));rng=np.random.default_rng(3);duck=np.ones(n)
def bp(x,a,b):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/b)**4)*(1-1/(1+(q/a)**4)),len(x))
def add(at,x,g=1,pan=0):
    i=int(at*SR);x=x[:max(0,n-i)];o[i:i+len(x),0]+=x*g*(1-pan);o[i:i+len(x),1]+=x*g*(1+pan)
T=lambda L:np.arange(int(L*SR))/SR
V=[k*3+1.5 for k in range(5)];FIN=16.5
# подклад и бас: ля минор, фа, ре минор, ми минор
for k,c in enumerate([(55,220,261.6,329.6),(43.65,174.6,220,261.6),(36.7,146.8,220,293.7),(41.2,164.8,196,246.9),(55,220,261.6,329.6)]):
    x=T(3.3);e=np.minimum(1,x/.25)*np.minimum(1,(3.3-x)/.3)
    for f in c[1:]:
        for d,p in((-.5,-.6),(.5,.6)):add(k*3,sum(np.sin(2*np.pi*(f+d)*h*x+h)/h**1.9 for h in range(1,8))*e,.02,p)
    for b in range(12):
        x2=T(.24);add(k*3+b*.25,np.tanh(2*sum(np.sin(2*np.pi*c[0]*h*x2)/h for h in range(1,6)))*np.exp(-x2*9),.11 if b%2 else .06)
    for i in range(24):
        x3=T(.3);f=c[1+(i*2)%3]*(4 if i%4==3 else 2);add(k*3+i*.125,np.sin(2*np.pi*f*x3)*np.exp(-x3*16),.022,.7*(-1)**i)
x=T(4);e=np.minimum(1,x/.05)*np.exp(-np.maximum(0,x-1.5)*1.3)
for f in(55,110,220,261.6,329.6,440):add(15,sum(np.sin(2*np.pi*(f+d)*x*1)for d in(-.4,.4))*e,.028)
def kick(at,g=.5):
    x=T(.35);add(at,np.sin(2*np.pi*(46*x+130*(1-np.exp(-x*32))/32))*np.exp(-x*9),g);i=int(at*SR);m=min(n-i,int(.22*SR));duck[i:i+m]=np.minimum(duck[i:i+m],np.linspace(.45,1,m))
for b in range(30):
    if b%6!=3:kick(b*.5,.36)
for i in range(120):
    x=T(.05);add(i*.125,bp(rng.standard_normal(len(x)),7000,15000)*np.exp(-x*90),.05 if i%4==2 else .018,.3*(-1)**i)
def imp(at,g):
    x=T(2);kick(at,.75*g);add(at,np.sin(2*np.pi*(34*x+70*(1-np.exp(-x*12))/12))*np.exp(-x*2.6),.5*g);add(at,bp(rng.standard_normal(len(x)),60,3500)*np.exp(-x*13),.7*g)
    y=T(.45);sq=sum(np.sign(np.sin(2*np.pi*f*y)) for f in(196,207.6))*np.exp(-y*11);add(at,bp(sq,150,2400),.075*g)
def rise(at,L,g):
    x=T(L);w=rng.standard_normal(len(x));add(at,(bp(w,300,1500)*(1-x/L)+bp(w,2500,9000)*(x/L))*(x/L)**2.5,g)
for v in V:rise(v-.7,.7,.3);imp(v,.85)
rise(15,1.5,.6);imp(FIN,1.25)
for k in range(1,6):                                   # пролет камеры
    x=T(1.1);add(k*3-.25,bp(rng.standard_normal(len(x)),180,900)*np.sin(np.pi*x/1.1)**2,.35,.4*(-1)**k)
def type_(a,b,m):
    for t in np.linspace(a,b,m):
        x=T(.03);add(t+rng.uniform(-.006,.006),bp(rng.standard_normal(len(x)),1800,6000)*np.exp(-x*190),.13,rng.uniform(-.2,.4))
for k in range(5):type_(k*3+(.1 if k==0 else .4),k*3+(.7 if k==0 else 1.0),16);type_(k*3+1.62,k*3+2.15,15)
type_(16.7,17.6,24)
o*=duck[:,None]**.6;f=int(.9*SR);o[-f:]*=np.linspace(1,0,f)[:,None]
o=np.tanh(o*1.5);o*=.86/np.abs(o).max()
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
