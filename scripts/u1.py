"""S/2025 U1: trailed point source photometry from archived residual pixels. The same estimator, masks and search box serve the target, the JPL track and every control."""
import os,re
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import spline_filter
from scipy.signal import fftconvolve
import core as c
A_LO,A_HI=54000.,58500.          # radius search, km
GA,GT=np.arange(A_LO,A_HI+1,100.),np.arange(0,360,.5)  # search grid
BLOCK=10.                        # longitude block, deg: one trial is the best track in one block
def horizons_table(w):
    """the raw JPL Horizons text: jd, RA, Dec, offset east, offset north (arcsec)"""
    with open(os.path.join(c.RAW,f'horizons_75052_{w}.txt'),encoding='utf8') as f:x=f.read()
    m=re.search(r'\$\$SOE\n(.*?)\$\$EOE',x,re.S)
    if m is None or 'S2025_U1 (75052)' not in x or '{source: ura184_merged}' not in x or '(-170)' not in x:raise ValueError('Horizons table header or markers '+w)
    v=np.array([[float(l.split(',')[i]) for i in(0,3,4,5,6)] for l in m.group(1).splitlines()])
    if len(v)!=73 or np.ptp(np.diff(v[:,0]))>2e-8:raise ValueError('Horizons table rows '+w)
    return v
class Epoch:
    def __init__(s,w,det='nrcb1',M=5,mask_ophelia=True):
        with np.load(os.path.join(c.RAW,f'u1pix_{det}_{w}.npz')) as z:s.q,s.sg,s.T,s.J,s.C,s.ex,s.exp,s.psf=[z[k] for k in('q','sg','T','J','C','ex','exp_s','psf')]
        s.w=w;s.det=det;s.exp=float(s.exp);s.psf=float(s.psf);s.sg=s.sg.astype(float);s.jd0=float(s.T.mean());s.n=len(s.T);s.E,s.N,s.L,s.D=c.frame(c.pos(w,'Uranus',s.T));s.d0=c.pos(w,'Uranus',np.array([s.jd0]))[0,2]*c.AU
        s.good=s.q>-32767
        if mask_ophelia: # Ophelia sits at the ura115 place; the reduction had masked the ura184 place, about half an orbit away
            x,y,ok=c.kernel('ura115',w,'Ophelia',s.T);yy,xx=np.mgrid[:s.q.shape[1],:s.q.shape[2]];r=.35*np.sqrt(np.abs(np.linalg.det(s.J)))
            for k in range(s.n):s.good[k]&=np.hypot(xx-s.C[k,0]-s.J[k,0,0]*x[k]-s.J[k,0,1]*y[k],yy-s.C[k,1]-s.J[k,1,0]*x[k]-s.J[k,1,1]*y[k])>r[k]
        s.maps(np.where(s.good,s.q/100.,0.));s.setM(M);s.h=horizons_table(w);s.hx,s.hy=CubicSpline(s.h[:,0],s.h[:,3]),CubicSpline(s.h[:,0],s.h[:,4])
    def maps(s,v):
        h=int(np.ceil(4.5*s.psf));y,x=np.mgrid[-h:h+1,-h:h+1];g=np.exp(-(x*x+y*y)/2/s.psf**2);g/=g.sum();s.g=g
        s.A=np.stack([fftconvolve(v[k]/s.sg,g,'same') for k in range(len(v))]);s.B=np.stack([fftconvolve(s.good[k]/s.sg**2,g*g,'same') for k in range(len(v))]);s.B=np.maximum(s.B,0)
        s.A3=np.stack([spline_filter(a) for a in s.A]);s.B3=np.stack([spline_filter(a) for a in s.B]);b=s.B[s.B>0];s.ref=float(np.percentile(b,75))
    def setM(s,M):s.M=M;s.u=(np.arange(M)+.5)/M-.5;s.v=np.arange(2*M-1)/(2.*M)+.5/M-.5
    def orbit_xy(s,k,a,th,u):
        """offsets for frames k, tracks a (km) and th (rad at jd0), at sub exposure times u (fraction of the exposure). Shape: frames, times, tracks"""
        k=np.atleast_1d(k);n=c.nmean(a);r=lambda v:v[k][:,None,None];t=(r(s.T)-r(s.D)/c.C/86400)-(s.jd0-s.d0/c.C/86400)+np.asarray(u)[None,:,None]*s.exp/86400;q=th+n*86400*t;d=lambda X,Y:(X[k]@Y)[:,None,None]
        z=a*(np.cos(q)*d(s.L,c.U_)+np.sin(q)*d(s.L,c.V_));q=q-n*z/c.C;co,si=a*np.cos(q),a*np.sin(q);kk=206264.806/(r(s.D)+z);return (co*d(s.E,c.U_)+si*d(s.E,c.V_))*kk,(co*d(s.N,c.U_)+si*d(s.N,c.V_))*kk
    def pix(s,k,x,y):
        J=s.J[k][:,:,:,None,None];return s.C[k,1][:,None,None]+J[:,1,0]*x+J[:,1,1]*y,s.C[k,0][:,None,None]+J[:,0,0]*x+J[:,0,1]*y
    @staticmethod
    def take(M,k,p,order):
        """bilinear (order 1) or cubic spline (order 3) reading of the stack M at rows and columns p for frames k"""
        n,ny,nx=M.shape;f=M.ravel();y,x=np.clip(p[0],2,ny-4),np.clip(p[1],2,nx-4);i,j=np.floor(y).astype(np.int64),np.floor(x).astype(np.int64);v,u=y-i,x-j;b=(k[:,None,None]*ny+i)*nx+j
        if order==1:return (1-v)*((1-u)*f[b]+u*f[b+1])+v*((1-u)*f[b+nx]+u*f[b+nx+1])
        w=lambda t:((1-t)**3/6,(3*t**3-6*t**2+4)/6,(-3*t**3+3*t**2+3*t+1)/6,t**3/6);wy,wx=w(v),w(u);return sum(wy[g]*sum(wx[h]*f[b+(g-1)*nx+h-1] for h in range(4)) for g in range(4))
    def photo(s,xy,order=3):
        """xy(frames,u) gives offsets. Returns per integration numerator and weight for the trailed template. The weight holds the exact overlap of the sub exposures, so it does not depend on how many are used."""
        O=[];A,B=(s.A,s.B) if order==1 else (s.A3,s.B3);step=8 if order==1 else s.n
        for q in range(0,s.n,step):
            k=np.arange(q,min(s.n,q+step));P=s.take(A,k,s.pix(k,*xy(k,s.u)),order).mean(1);e=s.pix(k,*xy(k,np.array([-.5,.5])));d2=((e[0][:,1]-e[0][:,0])**2+(e[1][:,1]-e[1][:,0])**2)/s.M**2;D=s.take(B,k,s.pix(k,*xy(k,s.v)),order);W=0
            for j in range(2*s.M-1):m=np.arange(max(0,j-s.M+1),min(s.M-1,j)+1);W=W+sum(np.exp(-(2*mm-j)**2*d2/4/s.psf**2) for mm in m)/s.M**2*D[:,j]
            ok=W>.25*s.full(np.sqrt(d2)*s.M);O.append((P*ok,W*ok))
        return tuple(np.concatenate(v) for v in zip(*O))
    def full(s,L):
        """typical weight of an unmasked trail of L pixels"""
        d2=(L/s.M)**2;return s.ref*sum((s.M-abs(j))*np.exp(-j*j*d2/4/s.psf**2) for j in range(-s.M+1,s.M))/s.M**2
    def orbit(s,a,th,order=3):
        a,th=np.broadcast_arrays(np.atleast_1d(np.asarray(a,float)),np.radians(np.atleast_1d(np.asarray(th,float))));return s.photo(lambda k,u:s.orbit_xy(k,a,th,u),order)
    def jpl(s,dt=0.,scale=1.,order=3):
        dt,scale=np.atleast_1d(dt).astype(float),np.atleast_1d(scale).astype(float);tt=lambda k,u:s.T[k][:,None,None]+(np.asarray(u)[None,:,None]*s.exp+dt)/86400;return s.photo(lambda k,u:(s.hx(tt(k,u))*scale,s.hy(tt(k,u))*scale),order)
    @staticmethod
    def score(P,W,need=.5):
        w=W.sum(0);return np.where((W>0).mean(0)>=need,P.sum(0)/np.sqrt(np.maximum(w,1e-30)),0.)
    def measure(s,P,W):
        """summary of one track (single column)"""
        P,W=P[:,0],W[:,0];ok=W>0;f=P[ok]/W[ok];w=W[ok];F=P.sum()/W.sum();gr=[(P[s.ex==e].sum()/np.sqrt(W[s.ex==e].sum()) if W[s.ex==e].sum()>0 else None) for e in np.unique(s.ex)];sc=np.sqrt((w*(f-F)**2).sum()/(len(f)-1)/w.sum())
        return dict(score=float(P.sum()/np.sqrt(W.sum())),flux_dn_s=float(F),integrations_used=int(ok.sum()),integrations_total=s.n,integrations_positive=int((f>0).sum()),per_exposure_score=gr,flux_over_scatter_error=float(F/sc))
def grid(e):
    M=e.M;e.setM(3);a,t=np.meshgrid(GA,GT,indexing='ij');S=e.score(*e.orbit(a.ravel(),t.ravel(),order=1)).reshape(a.shape);e.setM(M);return S
def trials(e,S,lo):
    """best track in every 10 degree block of longitude for radii from lo to 58500 km: grid, then the same two step local refinement for every block"""
    S=np.where(GA[:,None]>=lo,S,-1e3);nb=int(360/BLOCK);i0=np.unravel_index(S.argmax(),S.shape);t0=GT[i0[1]];tb=int(t0//BLOCK);x=np.zeros((nb,2));sep=lambda v:np.abs((v-t0+180)%360-180)
    for b in range(nb):
        inb=(GT>=b*BLOCK)&(GT<(b+1)*BLOCK)&((sep(GT)>3)|(b==tb));i=np.unravel_index((S+1e4*inb).argmax(),S.shape);x[b]=GA[i[0]],GT[i[1]]
    for sa,st in((25.,.1),(5.,.02)):
        da,dt=[v.ravel() for v in np.meshgrid(np.arange(-4,5)*sa,np.arange(-5,6)*st,indexing='ij')];A=np.clip(x[:,:1]+da,lo,A_HI);b=np.arange(nb)[:,None]*BLOCK;Q=np.clip(x[:,1:]+dt,b,b+BLOCK-.01);bad=(sep(Q)<3)&(np.arange(nb)[:,None]!=tb)
        z=np.where(bad,-99.,e.score(*e.orbit(A.ravel(),Q.ravel())).reshape(A.shape));i=z.argmax(1);r=np.arange(nb);x=np.c_[A[r,i],Q[r,i]];sc=z[r,i]
    return [dict(block_deg=b*BLOCK,target=b==tb,score=float(sc[b]),a_km=float(x[b,0]),theta_deg=float(x[b,1])) for b in range(nb)]
def summary(T):
    t=[q for q in T if q['target']][0];v=np.array([q['score'] for q in T if not q['target']]);m=float(np.median(v));sd=float(1.4826*np.median(np.abs(v-m)));return dict(target_score=t['score'],controls=len(v),control_max=float(v.max()),control_median=m,control_robust_sd=sd,contrast_in_control_sd=(t['score']-m)/sd,ratio_to_best_control=t['score']/float(v.max()),controls_at_or_above_target=int((v>=t['score']).sum()))
def fit(e,a0,t0):
    """local maximum on a fine grid with a parabola, and leave one exposure out errors"""
    da,dt=np.arange(-400,401,20.),np.arange(-1.2,1.21,.04);a,t=np.meshgrid(a0+da,t0+dt,indexing='ij');P,W=e.orbit(a.ravel(),t.ravel())
    def best(sel):
        z=(P[sel].sum(0)/np.sqrt(np.maximum(W[sel].sum(0),1e-30))).reshape(a.shape);i,j=np.unravel_index(z.argmax(),z.shape);i,j=min(max(i,1),len(da)-2),min(max(j,1),len(dt)-2);v=lambda l,m,h:.5*(l-h)/(l-2*m+h)
        return a0+da[i]+20*v(z[i-1,j],z[i,j],z[i+1,j]),t0+dt[j]+.04*v(z[i,j-1],z[i,j],z[i,j+1])
    x=best(np.ones(e.n,bool));k=np.array([best(e.ex!=q) for q in np.unique(e.ex)]);n=len(k);se=np.sqrt((n-1)/n*((k-k.mean(0))**2).sum(0));return x,se
def plane_longitude(e,x,y):
    """longitude in the ring plane of sky offsets, deg"""
    R=np.stack([np.linalg.solve(np.array([[c.U_@e.E[k],c.V_@e.E[k]],[c.U_@e.N[k],c.V_@e.N[k]]]),[x[k],y[k]]) for k in range(e.n)]);return np.degrees(np.arctan2(R[:,1],R[:,0])),np.hypot(R[:,0],R[:,1])*e.D/206264.806
def injection(e,a,t,F):
    """adds a trailed source, drawn in the pixels with 41 steps, at 11 empty longitudes and measures it back"""
    th=t+30.*np.arange(1,12);P0,W0=e.orbit(np.full(11,a),th);v=np.zeros(e.q.shape);yy,xx=np.mgrid[:v.shape[1],:v.shape[2]];M=e.M;e.setM(41);h=int(np.ceil(4.5*e.psf));o=np.arange(-h,h+1)
    py,px=e.pix(np.arange(e.n),*e.orbit_xy(np.arange(e.n),np.full(11,a),np.radians(th),e.u));e.setM(M);nm=np.exp(-(o[:,None]**2+o**2)/2/e.psf**2).sum()
    for k in range(e.n):
        for j in range(11):
            for y,x in zip(py[k,:,j],px[k,:,j]):
                i0,j0=int(round(y)),int(round(x))
                if i0-h<0 or j0-h<0 or i0+h>=v.shape[1] or j0+h>=v.shape[2]:continue
                v[k,i0-h:i0+h+1,j0-h:j0+h+1]+=np.outer(np.exp(-(i0+o-y)**2/2/e.psf**2),np.exp(-(j0+o-x)**2/2/e.psf**2))/nm/41
    e2=Epoch.__new__(Epoch);e2.__dict__.update(e.__dict__);e2.maps(np.where(e.good,F*v/e.sg,0.));e2.ref=e.ref;P,W=e2.orbit(np.full(11,a),th);u=W.sum(0)>0;return (P.sum(0)[u]/W.sum(0)[u]/F).tolist()
CBET=[(2.05788,2.70,-2.74),(2.08461,3.55,-1.34),(2.11132,3.79,.31),(2.13816,3.30,1.87),(2.16488,2.33,3.18),(2.19296,.82,3.89),(2.21980,-.77,3.87),(2.24653,-2.21,3.20),(2.27324,-3.27,1.96),(2.30021,-3.77,.39)] # CBET 5593, day of February 2025 UT, offsets in arcsec
def run(w):
    e=Epoch(w);S=grid(e);T=trials(e,S,55000.);TF=trials(e,S,A_LO);t=[q for q in T if q['target']][0];(a,th),se=fit(e,t['a_km'],t['theta_deg']);o=dict(jd0=e.jd0,a_km=a,theta_deg=th,a_err_km=se[0],theta_err_deg=se[1],pixels_unmasked=int(e.good.sum()),pixel_checksum=float(np.abs(e.q[e.good].astype(np.int64)).sum()))
    o['target']=e.measure(*e.orbit(a,th));o['score_by_sub_exposures']={}
    for M in(1,3,5,7,9):e.setM(M);o['score_by_sub_exposures'][str(M)]=float(e.score(*e.orbit(a,th))[0])
    e.setM(5);o['trials_55000_58500']=T;o['summary']=summary(T);o['trials_54000_58500']=TF;o['summary_wide']=summary(TF)
    ph=th+np.arange(4,357.);z=e.score(*e.orbit(np.full(353,a),ph));o['fixed_radius_controls']=z.tolist();u=z[z!=0];o['fixed_radius_summary']=dict(longitudes=353,with_coverage=len(u),max=float(u.max()),median=float(np.median(u)),sd=float(u.std()))
    o['jpl_forced']=e.measure(*e.jpl());dt,sc=[v.ravel() for v in np.meshgrid(np.arange(-500,501,25.),np.linspace(.96,1.04,17))];z=e.score(*e.jpl(dt,sc));i=int(z.argmax());o['jpl_best_in_matched_box']=dict(score=float(z[i]),time_shift_s=float(dt[i]),radius_scale=float(sc[i]))
    x,y=[v[:,0,0] for v in e.orbit_xy(np.arange(e.n),np.array([a]),np.radians([th]),np.zeros(1))];hx,hy=e.hx(e.T),e.hy(e.T);l1,r1=plane_longitude(e,x,y);l2,r2=plane_longitude(e,hx,hy);o['jpl_separation_arcsec']=float(np.median(np.hypot(hx-x,hy-y)));o['jpl_minus_target_longitude_deg']=float(np.median((l2-l1+180)%360-180));o['jpl_plane_radius_km']=[float(r2.min()),float(r2.max())];o['horizons_rows']=len(e.h)
    inj=injection(e,a,th,o['target']['flux_dn_s']);o['injection_recovered_fraction']=dict(n=len(inj),median=float(np.median(inj)),min=min(inj),max=max(inj))
    L=Epoch(w,'nrcblong');q=L.measure(*L.orbit(a,th));z=L.score(*L.orbit(np.full(353,a),ph));u=z[z!=0];o['long_wave_forced']=dict(q,control_max=float(u.max()),control_with_coverage=len(u),controls_at_or_above=int((u>=q['score']).sum()))
    # Ophelia, not masked here
    f=Epoch(w,mask_ophelia=False);tt=e.jd0+c.TT-e.d0/c.C/86400;lon={}
    for K in('ura115','ura184'):p=c.state(K,w,'Ophelia',tt);lon[K]=float(np.degrees(np.arctan2(p@c.V_,p@c.U_))%360)
    aa,qq=[v.ravel() for v in np.meshgrid(np.arange(52600,55001,100.),lon['ura115']+np.arange(-4,4.01,.1),indexing='ij')];z=f.score(*f.orbit(aa,qq));i=int(z.argmax());x,y,_=c.kernel('ura184',w,'Ophelia',f.T);P,W=f.photo(lambda k,u:(np.broadcast_to(x[k][:,None,None],(len(k),len(np.atleast_1d(u)),1)),np.broadcast_to(y[k][:,None,None],(len(k),len(np.atleast_1d(u)),1))))
    o['ophelia']=dict(score=float(z[i]),a_km=float(aa[i]),longitude_deg=float(qq[i]%360),minus_ura115_deg=float((qq[i]-lon['ura115']+180)%360-180),minus_ura184_deg=float((qq[i]-lon['ura184']+180)%360-180),integrations_open_at_ura184_place=int((W>0).sum()),integrations_total=f.n)
    if w=='2025-02':
        T=np.array([2460707.5+d-1 for d,_,_ in CBET]);x,y=c.circ(w,a,np.radians(th),T,e.jd0);o['cbet_5593']=dict(n=10,jpl_median_separation_mas=1e3*float(np.median(np.hypot(e.hx(T)-[q[1] for q in CBET],e.hy(T)-[q[2] for q in CBET]))),median_separation_mas=1e3*float(np.median(np.hypot(x-[q[1] for q in CBET],y-[q[2] for q in CBET]))),max_separation_mas=1e3*float(np.hypot(x-[q[1] for q in CBET],y-[q[2] for q in CBET]).max()))
    return o
