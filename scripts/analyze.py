"""Offline replay. Reads only ../raw_inputs, writes results.json. No network code."""
import hashlib,concurrent.futures as cf
from scipy.stats import chi2
from core import *

import u1
def astrometry():
    """section 1: JWST centroids 2025 versus JPL kernels and versus a two epoch orbit refitted here from the frozen start"""
    clean={};led={w:dict(raw=0,excluded_neighbour=0,excluded_kernel_coverage=0,used=0,round1_excluded_kernel_coverage=0,round1_used=0) for w in EP}
    for (w,m),d in CEN.items():
        T=d[:,0];bad=np.zeros(len(T),bool)
        for o in MO+['Miranda','Ariel']:
            if o==m:continue
            if o in ID:x,y=orbit(w,T,FZ[o]['q'])
            else:x,y=horizons_off(w,o,np.clip(T,HZ[f'{w}|{o}'][0,0],HZ[f'{w}|{o}'][-1,0]))
            bad|=np.hypot(x-d[:,1],y-d[:,2])<.45
        clean[w,m]=d[~bad];g=~bad;ok=kernel('ura115',w,m,T)[2]&kernel('ura184',w,m,T)[2];r1=round1_window(w,m,T);l=led[w];l['raw']+=len(d);l['excluded_neighbour']+=int(bad.sum());l['excluded_kernel_coverage']+=int((g&~ok).sum());l['used']+=int((g&ok).sum());l['round1_excluded_kernel_coverage']+=int((g&~r1).sum());l['round1_used']+=int((g&r1).sum())
    tot={k:sum(led[w][k] for w in EP) for k in led['2025-02']}
    for l in [tot]+list(led.values()):
        if l['raw']!=l['excluded_neighbour']+l['excluded_kernel_coverage']+l['used'] or l['raw']!=l['excluded_neighbour']+l['round1_excluded_kernel_coverage']+l['round1_used']:raise ValueError('ledger')
    out=dict(ledger=dict(led,total=tot))
    for m in MO:
        D={w:clean[w,m] for w in EP}
        def res(q,DD):return np.concatenate([np.r_[(lambda xy:np.r_[xy[0]-d[:,1],xy[1]-d[:,2]])(orbit(w,d[:,0],q))] for w,d in DD.items()])/.02
        xs=[1e-3,.1,1e-3,1e-3,1e-3,1e-3,1e-3];q=np.array(FZ[m]['q'])
        for _ in range(2):
            Dk={}
            for w in D:x,y=orbit(w,D[w][:,0],q);r=np.hypot(x-D[w][:,1],y-D[w][:,2]);Dk[w]=D[w][r<max(4*np.median(r),.02)]
            q=least_squares(res,q,args=(Dk,),loss='soft_l1',x_scale=xs,max_nfev=30).x
        o=dict(n_deg_per_day=q[0],period_days=360/q[0],published_n=360/PUB[m],a_from_n_km=a_of_n(q[0]),e=np.hypot(q[2],q[3]),i_deg=np.degrees(np.hypot(q[4],q[5])),radius_scale=q[6])
        for w in EP:
            d=D[w];T=d[:,0];x,y=orbit(w,T,q);o[w]=dict(n=len(T),fit_mas=1e3*np.median(np.hypot(x-d[:,1],y-d[:,2])))
            for K in('ura115','ura184'):
                x,y,ok=kernel(K,w,m,T);r=np.hypot(x-d[:,1],y-d[:,2])[ok];o[w][K+'_mas']=1e3*np.median(r);o[w][K+'_n']=int(ok.sum());r1=round1_window(w,m,T);x,y,_=kernel(K,w,m,T,7);r=np.hypot(x-d[:,1],y-d[:,2]);o[w][K+'_mas_barycentre']=1e3*np.median(r);o[w][K+'_mas_round1']=1e3*np.median(r[r1])
            rng=pos(w,'Uranus',T)[:,2].mean()*AU;
            for K in('ura115','ura184','fit'):
                f=(lambda t:orbit(w,t,q)) if K=='fit' else (lambda t:kernel(K,w,m,t)[:2])
                x,y=f(T);x2,y2=f(T+60/86400);vx,vy=(x2-x)/60,(y2-y)/60;ok=np.hypot(x-d[:,1],y-d[:,2])<max(3*np.median(np.hypot(x-d[:,1],y-d[:,2])),.05)
                if K!='fit':ok&=kernel(K,w,m,T)[2]
                if K=='ura115':r1=ok&round1_window(w,m,T);o[w]['ura115_lon_deg_round1_coverage']=float(((d[:,1]-x)*vx+(d[:,2]-y)*vy)[r1].sum()/(vx**2+vy**2)[r1].sum()*q[0]/86400)
                tt=((d[:,1]-x)*vx+(d[:,2]-y)*vy)[ok].sum()/(vx**2+vy**2)[ok].sum();o[w][K+'_late_s']=float(tt);o[w][K+'_lon_deg']=float(tt*q[0]/86400)
            o[w]['ura184_km']=o[w]['ura184_mas']/1e3/206264.806*rng
        out[m]=o
    med=lambda w,k:float(np.median([out[m][w][k] for m in MO if m!='Perdita']));out['medians_10_moons_without_perdita']={w:{k:med(w,k) for k in ['fit_mas']+[K+s for K in('ura115','ura184') for s in('_mas','_mas_round1','_mas_barycentre')]} for w in EP}
    out['ura184_minus_horizons_max_mas']={}
    for ce in(7,799):
        v=[]
        for w in EP:
            for m in MO:T=HZ[f'{w}|Uranus'][:,0];k=np.array(KER[f'ura184|{w}|{ID[m]}']['jd_tdb']);te=T+TT-HZ[f'{w}|Uranus'][:,3]*AU/C/86400;T=T[(te>k[0]+.002)&(te<k[-1]-.002)];x,y,_=kernel('ura184',w,m,T,ce);a,b=horizons_off(w,m,T);v.append(np.hypot(x-a,y-b).max())
        out['ura184_minus_horizons_max_mas'][str(ce)]=1e3*float(max(v))
    return out
G=np.arange(-85,86)*.03
def holdout():
    """section 2: epochs never used in the fit. Candidate peaks are searched near all three predictions, so no model is favoured"""
    S=np.load(os.path.join(RAW,'holdout_stamps.npz'));CT=np.load(os.path.join(RAW,'holdout_counts.npz'));NI=js('holdout_images.json');M=js('holdout_meta.json');out={};X,Y=np.meshgrid(G,G)
    for k in sorted(M):
        w,m=k.split('|');q=M[k];A=S[k].astype(float);g=np.isfinite(A);rec=dict(date=q['date'],jd=q['jd'],status='not covered');out.setdefault(w,{})[m]=rec
        T=np.array([q['jd']]);f0=np.array(orbit(w,T,np.array(FZ[m]['q']))).ravel()
        P={'frozen':np.zeros(2),'ura115':np.array(kernel('ura115',w,m,T)[:2]).ravel()-f0,'ura184':np.array(kernel('ura184',w,m,T)[:2]).ravel()-f0};rec['d']={a:b.tolist() for a,b in P.items()}
        near=np.zeros_like(g)
        for v in P.values():near|=np.hypot(X-v[0],Y-v[1])<.3
        t=np.array(q['trail']);dk=(np.hypot(X,Y)<.25+np.hypot(*t)/2).astype(float);full=fftconvolve((~g).astype(float),dk,'same')<.03*dk.sum() # at most 3 percent missing pixels within 0.25 arcsec plus half a trail
        oth=[np.array(kernel('ura115',w,mm,T)[:2]).ravel()-f0 for mm in MO if mm not in(m,'Perdita')]
        cov=full.copy();rec['images_in_visit']=NI[w];rec['images_at_prediction']=int(CT[k][85,85])
        for v in oth:full&=np.hypot(X-v[0],Y-v[1])>.2 # never take another moon for this one
        if q['n']<1 or (full&near).sum()<.5*near.sum():rec['status']='not searched: '+('outside the images' if q['n']<1 or (cov&near).sum()<.5*near.sum() else 'other moons too close');continue
        u=np.linspace(-.5,.5,41);kx=np.arange(-30,31)*.03;KX,KY=np.meshgrid(kx,kx);K=sum(np.exp(-((KX-a*t[0])**2+(KY-a*t[1])**2)/2/.045**2) for a in u);K-=K.mean();K/=np.sqrt((K**2).sum())
        F=fftconvolve(np.where(g,A,0.),K[::-1,::-1],'same');best=None
        for i,j in np.argwhere((F==maximum_filter(F,5))&near&full):
            r=np.hypot(X-G[j],Y-G[i]);an=(r>.35+np.hypot(*t)/2)&(r<.9+np.hypot(*t)/2)&g
            if an.sum()<300:continue
            s=1.4826*np.median(np.abs(F[an]-np.median(F[an])));z=(F[i,j]-np.median(F[an]))/s
            if best is None or z>best[0]:best=(z,i,j)
        if best is None or best[0]<5:
            rec['status']='searched, no peak above 5 sigma'+('' if best is None else ' (best %.1f)'%best[0])
            if best is not None and best[0]>4:rec['weak']=dict(sn=best[0],obs=[G[best[2]],G[best[1]]])
            continue
        z,i,j=best
        if not(0<i<170 and 0<j<170):continue
        c=F[i-1:i+2,j-1:j+2];dy=(c[2,1]-c[0,1])/2/(2*c[1,1]-c[0,1]-c[2,1]);dx=(c[1,2]-c[1,0])/2/(2*c[1,1]-c[1,0]-c[1,2])
        rec.update(status='measured',sn=z,obs=[G[j]+.03*dx,G[i]+.03*dy],images_at_peak=int(CT[k][i,j]))
    for w,R in out.items():
        ms=[m for m in R if R[m]['status']=='measured'];V=dict(date=R['Puck']['date'],n_pairs=len(R),n_measured=len(ms),n_in_median=len([m for m in ms if m!='Perdita']),moons=R,models={},images_per_measured_moon={m:R[m]['images_at_peak'] for m in ms})
        for K in('frozen','ura115','ura184'):
            d={m:np.array(R[m]['obs'])-np.array(R[m]['d'][K]) for m in ms};cal=[m for m in ms if m!='Perdita'];o=np.median([d[m] for m in cal],0) if len(cal)>=2 else np.array([np.nan]*2)
            r={m:1e3*float(np.hypot(*(d[m]-o))) for m in ms};V['models'][K]=dict(offset=[None if np.isnan(v) else float(v) for v in o],resid_mas=r if len(cal)>=2 else None,median_mas_without_perdita=float(np.median([r[m] for m in cal])) if len(cal)>=2 else None)
        if len(cal)>=2: # how much the pointing model matters. frozen: offset taken from the frozen fit, so it knows neither kernel
            D={K:{m:np.array(R[m]['obs'])-np.array(R[m]['d'][K]) for m in ms} for K in('frozen','ura115','ura184')};fo=np.median([D['frozen'][m] for m in cal],0);V['offset_sensitivity']={}
            for K in('ura115','ura184'):
                d=D[K];md=lambda f:1e3*float(np.median([np.hypot(*(d[m]-f(m))) for m in cal]));full=np.median([d[m] for m in cal],0);strong=[m for m in cal if R[m]['sn']>=6]
                V['offset_sensitivity'][K]=dict(fitted_median=md(lambda m:full),leave_one_out=md(lambda m:np.median([d[u] for u in cal if u!=m],0)),mean_offset=md(lambda m:np.mean([d[u] for u in cal],0)),frozen_fit_offset=md(lambda m:fo),no_offset=md(lambda m:np.zeros(2)),threshold_6_sigma=1e3*float(np.median([np.hypot(*(d[m]-np.median([d[u] for u in strong],0))) for m in strong])) if len(strong)>=2 else None,moons_at_6_sigma=len(strong),perdita_mas=1e3*float(np.hypot(*(d['Perdita']-full))) if 'Perdita' in d else None,perdita_no_offset_mas=1e3*float(np.hypot(*d['Perdita'])) if 'Perdita' in d else None)
        if len(cal)==1 and 'Perdita' in ms:V['pair_mas']={K:1e3*float(np.hypot(*((np.array(R['Perdita']['obs'])-np.array(R['Perdita']['d'][K]))-(np.array(R[cal[0]]['obs'])-np.array(R[cal[0]]['d'][K]))))) for K in('frozen','ura115','ura184')}
        out[w]=V
    return out
def longitudes(H,A,round1=False):
    """section 3: longitude residuals (JWST minus model, degrees) at every epoch after the per visit pointing offset, for the frozen orbit and for ura115"""
    o={}
    for m in MO:
        o[m]={}
        for K in('frozen','ura115','ura184'):
            L=[]
            for w,V in H.items():
                r=V['moons'][m];off=V['models'][K]['offset']
                if r['status']!='measured' or off[0] is None:continue
                T=np.array([r['jd'],r['jd']+60/86400]);x,y=orbit(w,T,np.array(FZ[m]['q'])) if K=='frozen' else kernel(K,w,m,T)[:2];v=np.array([x[1]-x[0],y[1]-y[0]])/60;d=np.array(r['obs'])-np.array(r['d'][K])-np.array(off);t=float(d@v/(v@v));n=FZ[m]['q'][0]
                L.append(dict(date=V['date'],jd=r['jd'],dlon_deg=t*n/86400,err_deg=float(.025/np.hypot(*v)*n/86400),cross_mas=1e3*float(abs(d[0]*v[1]-d[1]*v[0])/np.hypot(*v))))
            for w in EP:L.append(dict(date=w,jd=float(CEN[w,m][:,0].mean()),dlon_deg=A[m][w]['ura115_lon_deg_round1_coverage' if round1 and K=='ura115' else {'frozen':'fit'}.get(K,K)+'_lon_deg'],err_deg=float(.02*pos(w,'Uranus',np.array([CEN[w,m][:,0].mean()]))[0,2]*AU/206264.806/FZ[m]['a']*180/np.pi),cross_mas=0.))
            L.sort(key=lambda v:v['jd']);o[m][K]=L
    chk={}
    for m in('Perdita','Belinda','Mab'):
        t=[];l=[]
        for w in list(H)+list(EP):
            k=KER.get(f'ura115|{w}|{ID[m]}')
            if k:x=np.array(k['xyz']);j=len(x)//2;t.append(k['jd_tdb'][j]);l.append(np.degrees(np.arctan2(x[j]@V_,x[j]@U_)))
        t,l=np.array(t),np.array(l);i=np.argsort(t);t,l=t[i],l[i];n=FZ[m]['q'][0];best=None
        for dn in np.arange(-.12,.12,.0005):
            r=l-(n+dn)*(t-t[0]);c=np.degrees(np.angle(np.exp(1j*np.radians(r)).mean()));e=np.sqrt(np.mean(((r-c+180)%360-180)**2));best=min(best or (9e9,0),(e,dn))
        chk[m]=dict(rms_deg_about_uniform=best[0],n_minus_frozen_n=best[1])
    o['ura115_uniformity']=chk
    return o
N0=564.247;wrap=lambda v:(v+180)%360-180
def lon_of(x):return np.degrees(np.arctan2(x@V_,x@U_))
def wobble_fit(t,l,s,P=None):
    """constant rate, with a sinusoid of period P if given. The rate is solved exactly on every turn count within 0.06 deg per day"""
    r0=int(np.argmin(np.abs(t-2460955.8)));best=None
    for n in np.arange(N0-.06,N0+.0601,.005):
        r=wrap(l-l[r0]-n*(t-t[r0]));M=[np.ones_like(t),t-t[r0]]+([] if P is None else [np.cos(2*np.pi*(t-2460000)/P),np.sin(2*np.pi*(t-2460000)/P)]);M=np.stack(M,1);q=np.linalg.lstsq(M/s[:,None],r/s,rcond=None)[0];c2=float((((r-M@q)/s)**2).sum())
        if best is None or c2<best['chi2']-1e-9:best=dict(chi2=c2,n=n+q[1],l0=l[r0]+q[0],t0=t[r0],q=q,cov=np.linalg.inv((M/s[:,None]).T@(M/s[:,None])))
    return best
def seven(L):
    """the seven JWST longitudes of Perdita: ura115 longitude read from the kernel plus the measured difference"""
    ids={M['date']:w for w,M in ((k.split('|')[0],v) for k,v in js('holdout_meta.json').items())};e=[]
    for q in L['Perdita']['ura115']:
        w=ids.get(q['date'],q['date']);t=q['jd']+TT-pos(w,'Uranus',np.array([q['jd']]))[0,2]*AU/C/86400;k=[lon_of(state(K,w,'Perdita',t)) for K in('ura115','ura184')];e.append((t,k[0]+q['dlon_deg'],q['err_deg'],k[0],k[1]))
    return np.array(e).T,[q['date'] for q in L['Perdita']['ura115']]
def libration(L,H,L1):
    """section 3b: Perdita longitude about uniform motion in both kernels and in JWST data (period taken from ura115, then scanned)"""
    D=js('perdita_kernels_2000_2028.json');o={}
    for K in('ura115','ura184'):
        if D[K]['center']!=7:raise ValueError('kernel centre')
        t=np.array(D[K]['jd_tdb']);l=lon_of(np.array(D[K]['xyz']));n=max((abs(np.exp(1j*np.radians(l-n*(t-t[0]))).mean()),n) for n in np.arange(N0-.1,N0+.1,.0005))[1];r=l-n*(t-t[0]);r=wrap(r-np.degrees(np.angle(np.exp(1j*np.radians(r)).mean())));sl=np.polyfit(t-t.mean(),r,1);u=r-np.polyval(sl,t-t.mean());g=[]
        for p in np.r_[1805.,np.arange(400,3000,5.)]:M=np.c_[np.ones_like(t),t-t.mean(),np.cos(2*np.pi*(t-2460000)/p),np.sin(2*np.pi*(t-2460000)/p)];q=np.linalg.lstsq(M,r,rcond=None)[0];g.append((np.std(r-M@q),p,np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2]))))
        b=min(g);o[K]=dict(samples=len(t),first_year=2000+(t[0]-2451545)/365.25,last_year=2000+(t[-1]-2451545)/365.25,best_period_days=b[1],amplitude_at_1805_d_deg=g[0][2],phase_at_1805_d_deg=g[0][3],n_deg_per_day='%.5f'%(n+sl[0]),rms_about_uniform_deg=float(u.std()))
    (t,l,s,k115,k184),dates=seven(L);P=1805.;u=wobble_fit(t,l,s);f=wobble_fit(t,l,s,P);ref=lambda T:f['l0']+f['n']*(T-f['t0']);amp=float(np.hypot(*f['q'][2:]));ph=float(np.degrees(np.arctan2(f['q'][3],f['q'][2])));g=f['q'][2:]/amp;C2=f['cov'][2:,2:];h=np.array([-g[1],g[0]])/amp;Q=lambda c,d:dict(chi2=c,dof=d,p=float(chi2.sf(c,d)))
    dv=wrap(l-ref(t));d15=np.array([wobble_fit(t,l,s,p)['chi2'] for p in np.arange(900,4001,100.)]);day=t.astype(int);ud=np.unique(day);ta=np.array([t[day==d].mean() for d in ud]);la=np.array([l[day==d][0]+np.mean(wrap(l[day==d]-l[day==d][0]-N0*(t[day==d]-t[day==d][0])))+N0*(t[day==d].mean()-t[day==d][0]) for d in ud])
    (t1,l1,s1,_,_),_=seven(L1);f1=wobble_fit(t1,l1,s1,P);i6=dates.index('2026-10-08 A sub');flat=np.full(7,.7);per=[1100.,1246.,1805.,2500.,4000.]
    o['jwst']=dict(n_points=len(t),n_dates=len(ud),dates=dates,jd=t.tolist(),deviation_deg=dv.tolist(),err_deg=s.tolist(),ura115_deviation_deg=wrap(k115-ref(t)).tolist(),ura184_deviation_deg=wrap(k184-ref(t)).tolist(),ref_longitude_deg=float(f['l0']),ref_rate='%.6f'%f['n'],ref_jd='%.6f'%f['t0'],uniform=Q(u['chi2'],5),n_uniform='%.5f'%u['n'],wobble_1805=Q(f['chi2'],3),n_deg_per_day='%.5f'%f['n'],amplitude_deg=amp,amplitude_err_deg=float(np.sqrt(g@C2@g)),phase_deg=ph,phase_err_deg=float(np.degrees(np.sqrt(h@C2@h))),period_scan=[[float(p),float(c)] for p,c in zip(np.arange(900,4001,100.),d15)],chosen_periods=[dict(period_days=p,chi2=v['chi2'],amplitude_deg=float(np.hypot(*v['q'][2:]))) for p in per for v in [wobble_fit(t,l,s,p)]],
        sensitivity=dict(errors_0p7_deg_seven_points=Q(wobble_fit(t,l,flat)['chi2'],5),errors_0p7_deg_in_quadrature=Q(wobble_fit(t,l,np.hypot(s,.7))['chi2'],5),errors_0p7_deg_five_dates=Q(wobble_fit(ta,la,np.full(5,.7))['chi2'],3)),round1_coverage=dict(ura184_deviation_october_2026_A_sub_deg=float(wrap(k184[i6]-f1['l0']-f1['n']*(t[i6]-f1['t0']))),uniform=Q(wobble_fit(t1,l1,s1)['chi2'],5),wobble_1805=Q(wobble_fit(t1,l1,s1,P)['chi2'],3),errors_0p7_deg_seven_points=Q(wobble_fit(t1,l1,flat)['chi2'],5)))
    q1=js('round1_perdita_points.json');tq,lq,sq=[np.array(q1[k]) for k in('jd','deviation_deg','err_deg')];lq=lq+N0*(tq-tq[0]);o['round1_seven_points']=dict(uniform=Q(wobble_fit(tq,lq,sq)['chi2'],5),wobble_1805=Q(wobble_fit(tq,lq,sq,P)['chi2'],3),errors_0p7_deg=Q(wobble_fit(tq,lq,flat)['chi2'],5),round1_quoted_six_points=Q(wobble_fit(tq[1:],lq[1:],flat[1:])['chi2'],4))
    # the 4 sigma Perdita peak of 2023-02-06, below the detection threshold and not used in the fit
    w='02739003001';q=H[w]['moons']['Perdita'];wk=q['weak'];T=np.array([q['jd'],q['jd']+60/86400]);x,y,_=kernel('ura115',w,'Perdita',T);v=np.array([x[1]-x[0],y[1]-y[0]])/60;off=np.array(H[w]['models']['ura115']['offset']);n=f['n'];tt=q['jd']+TT-pos(w,'Uranus',np.array([q['jd']]))[0,2]*AU/C/86400;l115=float(lon_of(state('ura115',w,'Perdita',tt)));d=np.array(wk['obs'])-np.array(q['d']['ura115'])-off;obs=float(d@v/(v@v))*n/86400;e=float(.025/np.hypot(*v)*n/86400);wv=f['q'][2]*np.cos(2*np.pi*(tt-2460000)/P)+f['q'][3]*np.sin(2*np.pi*(tt-2460000)/P);t8,l8,s8=np.r_[t,tt],np.r_[l,l115+obs],np.r_[s,e];sc=[[float(p),wobble_fit(t8,l8,s8,p)['chi2']] for p in np.arange(1000,4001,100.)]
    o['period_scan_with_2023_02']=sc;o['out_of_sample_2023_02']=dict(sn=wk['sn'],jwst_minus_ura115_deg=obs,cross_track_mas=1e3*float(abs(d[0]*v[1]-d[1]*v[0])/np.hypot(*v)),predicted_by_jwst_wobble_deg=float(wrap(ref(tt)+wv-l115)),predicted_by_uniform_motion_deg=float(wrap(u['l0']+u['n']*(tt-u['t0'])-l115)),err_deg=e);o['phase_shift_jwst_minus_ura115_deg']=float(wrap(ph-o['ura115']['phase_at_1805_d_deg']))
    F=lambda yr:(lambda T:float(f['q'][2]*np.cos(2*np.pi*(T-2460000)/P)+f['q'][3]*np.sin(2*np.pi*(T-2460000)/P)))(2451545+(yr-2000)*365.25);o['jwst']['predicted_deviation_deg']={'2027.0':F(2027.),'2027.5':F(2027.5)}
    return o
def seams():
    """both ura184 segments evaluated at and around ET 788961600 (2025.0). The mismatch at the join is separated from the orbital motion over two seconds"""
    with np.load(os.path.join(RAW,'ura184_seam_states.npz')) as z:Z={k:z[k] for k in z.files}
    if float(Z['et_seam'])!=788961600.:raise ValueError('seam epoch')
    dt=Z['dt_days'];o={}
    for b in(706,707,708,709,710,711,712,713,714,715,725,726,727):
        A,B=Z[f'{b}_before'],Z[f'{b}_after']
        if Z[f'{b}_center'].tolist()!=[7,7]:raise ValueError('kernel centre in seam table')
        ra=[np.unwrap(np.radians(lon_of(q))*sg)*sg for q,sg in((A,-1),(B,1))];na,nb=np.degrees(np.polyfit(-dt,np.unwrap(ra[0]),1)[0]),np.degrees(np.polyfit(dt,np.unwrap(ra[1]),1)[0]);v=np.linalg.norm(B[0])*np.radians(nb)/86400
        o[str(b)]=dict(mismatch_at_join_m=1e3*float(np.linalg.norm(A[0]-B[0])),motion_in_2_s_km=2*v,rate_before='%.5f'%na,rate_after='%.5f'%nb,rate_change=nb-na)
    o['largest_mismatch_m']=max(v['mismatch_at_join_m'] for v in o.values());o['largest_rate_change_deg_per_day']=max(abs(v['rate_change']) for k,v in o.items() if k!='largest_mismatch_m');return o
def newmoon():
    """section 4: S/2025 U1. Photometry, matched trials and controls are in u1.py; here the two dates are linked"""
    with cf.ThreadPoolExecutor(2) as ex:o=dict(zip(EP,ex.map(u1.run,EP)))
    lt=lambda w,j:pos(w,'Uranus',np.array([j]))[0,2]*AU/C/86400;j1,j2=o['2025-02']['jd0'],o['2025-10']['jd0'];dt=(j2-lt('2025-10',j2))-(j1-lt('2025-02',j1));dth=o['2025-10']['theta_deg']-o['2025-02']['theta_deg'];sth=np.hypot(o['2025-02']['theta_err_deg'],o['2025-10']['theta_err_deg']);al=[]
    def comb(sy):w1,w2=[1/(o[w]['a_err_km']**2+sy**2) for w in EP];return (w1*o['2025-02']['a_km']+w2*o['2025-10']['a_km'])/(w1+w2),(w1+w2)**-.5
    am,sa=comb(120.)
    for kk in range(606,620): # the 14 whole turn counts listed in Round 1
        n=(dth+360*kk)/dt;a=a_of_n(n);q=(a-am)/sa
        al.append(dict(within_four_sigma=bool(abs(q)<4),revolutions=kk,n_deg_per_day='%.4f'%n,period_days='%.5f'%(360/n),a_km=a,sigma_from_radius=q))
    for i,v in enumerate(sorted(al,key=lambda v:abs(v['sigma_from_radius']))):v['central_nine']=i<9
    o['link']=dict(interval_days=dt,longitude_step_deg=dth,longitude_step_err_deg=float(sth));o['aliases']=al;o['radius_combined_km']=am;o['radius_err_km_with_120_km_systematic']=sa;o['radius_for_other_systematics_km']={str(k):list(comb(float(k))) for k in(0,60,120,250)};o['radius_difference_between_dates_km']=o['2025-10']['a_km']-o['2025-02']['a_km']
    o['flux_ratio_october_over_february']=o['2025-10']['target']['flux_dn_s']/o['2025-02']['target']['flux_dn_s'];o['distance_ratio_squared']=float((pos('2025-02','Uranus',np.array([j1]))[0,2]/pos('2025-10','Uranus',np.array([j2]))[0,2])**2);return o
def image_frames():
    o={}
    with np.load(os.path.join(RAW,'frames_2026A.npz')) as z:
        for i in range(4):
            a=z[f'im{i}'];g=np.isfinite(a);o[f'im{i}']=dict(finite_pixels=int(g.sum()),robust_sigma=1.4826*float(np.median(np.abs(a[g]-np.median(a[g])))),sha256=hashlib.sha256(np.where(g,a,-1e9).astype('<f4').tobytes()).hexdigest());p=z[f'px{i}'];d=np.hypot(p[:,0]-p[:,2],p[:,1]-p[:,3]);o[f'im{i}']['kernel_distance_px']={m:float(v) for m,v in zip(MO,d) if m in('Perdita','Cupid','Mab')}
            w=gaussian_filter(np.where(g,a,0),1.);P=[]
            for m,q in zip(MO,p):
                if m in('Mab','Rosalind','Puck') and 6<q[0]<313 and 6<q[1]<313:
                    y,x=int(round(q[1])),int(round(q[0]));s=w[y-5:y+6,x-5:x+6];P.append(float(s.max()/o[f'im{i}']['robust_sigma']))
            o[f'im{i}']['peak_near_ura115_place']=P
    return o
def rnd(o):
    if isinstance(o,dict):return {k:rnd(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [rnd(v) for v in o]
    if isinstance(o,(float,np.floating)):
        if not np.isfinite(o):raise ValueError('non finite')
        return float('%.5g'%o) if abs(o)<1e4 and abs(o)>0 else round(float(o),1 if abs(o)<1e6 else 6)
    if isinstance(o,np.integer):return int(o)
    return o
def main(out):
    with cf.ThreadPoolExecutor(1) as ex:
        U=ex.submit(newmoon);H=holdout();A25=astrometry();L=longitudes(H,A25);R=dict(astrometry_2025=A25,holdout=H,longitude_residuals=L,perdita_libration=libration(L,H,longitudes(H,A25,True)),ura184_seam_2025=seams(),frames_2026=image_frames(),s2025u1=U.result())
    for m in MO:R['astrometry_2025'][m]['n_deg_per_day_full']='%.3f'%R['astrometry_2025'][m]['n_deg_per_day']
    n=dict(pairs=0,measured=0,no_peak=0,outside_images=0,moons_too_close=0)
    for V in H.values():
        for q in V['moons'].values():n['pairs']+=1;n['measured' if q['status']=='measured' else 'no_peak' if q['status'].startswith('searched') else 'outside_images' if 'outside' in q['status'] else 'moons_too_close']+=1
    if n['pairs']!=sum(v for k,v in n.items() if k!='pairs'):raise ValueError('holdout ledger')
    R['holdout_ledger']=n
    with open(out,'w',newline='\n') as f:f.write(json.dumps(rnd(R),indent=1,allow_nan=False,sort_keys=True)+'\n')
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT,'results.json'))
