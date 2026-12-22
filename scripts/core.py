"""Constants, geometry and readers shared by the offline scripts."""
import json,os,sys,re
import numpy as np
from scipy.optimize import least_squares,brentq,minimize
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates,gaussian_filter,maximum_filter
from scipy.signal import fftconvolve
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');RAW=os.path.join(ROOT,'raw_inputs')
AU=149597870.7;GM=5793951.3;J2=3510.7e-6;J4=-34.2e-6;RE=25559.;C=299792.458;TT=69.18/86400
PRA,PDE=np.radians(77.311),np.radians(15.175)
W_=np.array([np.cos(PDE)*np.cos(PRA),np.cos(PDE)*np.sin(PRA),np.sin(PDE)]);U_=np.cross([0,0,1.],W_);U_/=np.linalg.norm(U_);V_=np.cross(W_,U_)
def js(n):
    with open(os.path.join(RAW,n),encoding='utf8') as f:return json.load(f)
HZ={k:np.array(v,float) for k,v in js('horizons_jwst.json').items()};KER=js('naif_kernel_positions.json')
CEN={tuple(k.split('|')):np.array(v,float) for k,v in js('jwst_centroids.json').items()};FZ=js('frozen_two_epoch_orbits.json')
ID=dict(Bianca=708,Cressida=709,Desdemona=710,Juliet=711,Portia=712,Rosalind=713,Cupid=727,Belinda=714,Perdita=725,Puck=715,Mab=726);MO=list(ID);ID.update(Cordelia=706,Ophelia=707);T0=2460832.0;EP=('2025-02','2025-10')
PUB=dict(Bianca=.434579,Cressida=.463570,Desdemona=.473650,Juliet=.493065,Portia=.513196,Rosalind=.558460,Cupid=.612825,Belinda=.623527,Perdita=.638021,Puck=.761833,Mab=.922958)
_sp={}
def pos(w,n,T):
    if (w,n) not in _sp:a=HZ[f'{w}|{n}'];_sp[w,n]=CubicSpline(a[:,0],a[:,1:])
    return _sp[w,n](T)
def frame(P):
    ra,de=np.radians(P[:,0]),np.radians(P[:,1]);z=0*ra
    return np.stack([-np.sin(ra),np.cos(ra),z],-1),np.stack([-np.sin(de)*np.cos(ra),-np.sin(de)*np.sin(ra),np.cos(de)],-1),np.stack([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)],-1),P[:,2]*AU
def nmean(a):x=(RE/a)**2;return np.sqrt(GM/a**3)*(1+.75*J2*x-(9/32)*J2**2*x**2-(15/16)*J4*x**2)
def a_of_n(nd):return brentq(lambda a:np.degrees(nmean(a))*86400-nd,3e4,1e6)
def orbit(w,T,q):
    n,l0,k,h,p,s,f=q;a=a_of_n(n)*(1+f);x2=(RE/a)**2;wp=1.5*J2*x2*n;E,N,L,D=frame(pos(w,'Uranus',T));te=T-D/C/86400
    lam=np.radians(l0)+np.radians(n)*(te-T0);vp=np.arctan2(h,k)+np.radians(wp)*(te-T0);e=np.hypot(h,k);O=np.arctan2(s,p)-np.radians(wp)*(te-T0);i=np.hypot(p,s)
    M=lam-vp;r=a*(1-e*np.cos(M));th=lam+2*e*np.sin(M);z=r*i*np.sin(th-O);R=(r*np.cos(th))[:,None]*U_+(r*np.sin(th))[:,None]*V_+z[:,None]*W_
    k_=206264.806/(D+(R*L).sum(1));return (R*E).sum(1)*k_,(R*N).sum(1)*k_
def kernel(K,w,m,T,centre=799):
    """offsets from a JPL kernel read as bytes. The files use centre 7, the system barycentre; centre 799 (default) moves the origin to the planet, which is where JWST offsets start. ok marks epochs inside the archived grid"""
    k=KER[f'{K}|{w}|{ID[m]}']
    if k['center']!=7:raise ValueError('kernel centre')
    E,N,L,D=frame(pos(w,'Uranus',T));te=T+TT-D/C/86400;x=np.array(k['xyz'])
    if centre==799:
        p=KER[f'{K}|{w}|799']
        if p['center']!=7:raise ValueError('kernel centre')
        x=x-CubicSpline(p['jd_tdb'],p['xyz'])(k['jd_tdb'])
    c=CubicSpline(k['jd_tdb'],x);r=c(te);z=(r*L).sum(1);r=c(te-z/C/86400);kk=206264.806/(D+z)
    ok=(te>=k['jd_tdb'][0])&(te<=k['jd_tdb'][-1]);return (r*E).sum(1)*kk,(r*N).sum(1)*kk,ok
def state(K,w,m,t):
    """planet centred kernel position at emission time t (TDB)"""
    k,p=KER[f'{K}|{w}|{ID[m]}'],KER[f'{K}|{w}|799'];return CubicSpline(k['jd_tdb'],k['xyz'])(t)-CubicSpline(p['jd_tdb'],p['xyz'])(t)
def round1_window(w,m,T):
    """the shorter emission time window of the Round 1 kernel grids"""
    a,b=KER[f'ura184|{w}|{ID[m]}']['round1_span'];te=T+TT-pos(w,'Uranus',T)[:,2]*AU/C/86400;return (te>=a)&(te<=b)
def horizons_off(w,m,T):
    p,q=pos(w,'Uranus',T),pos(w,m,T);return (q[:,0]-p[:,0])*np.cos(np.radians(p[:,1]))*3600,(q[:,1]-p[:,1])*3600
def circ(w,a,th0,T,jd0):
    E,N,L,D=frame(pos(w,'Uranus',T));d0=pos(w,'Uranus',np.array([jd0]))[0,2]*AU;tt=(T-D/C/86400)-(jd0-d0/C/86400);n=nmean(a);th=th0+n*86400*tt
    R=lambda t:a*(np.cos(t)[:,None]*U_+np.sin(t)[:,None]*V_)
    z=(R(th)*L).sum(1);r=R(th-n*z/C);k=206264.806/(D+z);return (r*E).sum(1)*k,(r*N).sum(1)*k
