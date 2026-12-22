"""Draws the figures from ../raw_inputs and ../results.json. No network code."""
import json,os,sys,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import core as a,u1
from scipy.ndimage import gaussian_filter
G=np.arange(-85,86)*.03
ROOT=a.ROOT;OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(ROOT,'figures')
with open(sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT,'results.json'),encoding='utf8') as _f:R=json.load(_f)
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':300})
C1,C2,C3='#0b7a75','#d1495b','#e9a03b'
def stamps(name,ks,ncol,lim,title,size):
    S=np.load(os.path.join(ROOT,'raw_inputs','holdout_stamps.npz'));n=len(ks);nr=-(-n//ncol);f,ax=plt.subplots(nr,ncol,figsize=size);ax=np.atleast_1d(ax).ravel()
    for x in ax[n:]:x.set_axis_off()
    for x,k in zip(ax,ks):
        w,m=k.split('|');V=R['holdout'][w];q=V['moons'][m];A=S[k];g=np.isfinite(A);B=gaussian_filter(np.where(g,A,0),1.);X,Y=np.meshgrid(G,G);c=np.array(q['obs']) if q['status']=='measured' else np.zeros(2)
        near=g&(np.hypot(X-c[0],Y-c[1])<1.)&(np.hypot(X-c[0],Y-c[1])>.35);s=1.4826*np.median(np.abs(B[near]-np.median(B[near]))) if near.any() else 1.
        x.imshow(np.where(g,B/s,np.nan),origin='lower',extent=[G[0],G[-1]]*2,vmin=-3,vmax=15,cmap='gray_r')
        for K,col,mk in(('ura115',C1,'o'),('ura184',C2,'s')):
            o=V['models'][K]['offset'];o=[0,0] if o[0] is None else o;d=np.array(q['d'][K])+o;x.plot(*d,mk,mec=col,mfc='none',ms=11,mew=1.6)
        x.set_xlim(-lim,lim);x.set_ylim(-lim,lim);x.set_title(m+('' if q['status']!='measured' else f" ({q['images_at_peak']} image"+('s)' if q['images_at_peak']>1 else ')')),fontsize=8.5);x.tick_params(labelsize=7)
    h=[plt.Line2D([],[],marker='o',ls='',mec=C1,mfc='none',ms=9,mew=1.6),plt.Line2D([],[],marker='s',ls='',mec=C2,mfc='none',ms=9,mew=1.6)]
    f.legend(h,['JPL 2019 kernel (ura115)','JPL 2025 kernel (ura184, current)'],loc='lower center',ncol=2,frameon=False);f.suptitle(title,fontsize=11);f.supylabel('north offset (arcsec)',fontsize=9);f.text(.5,.065,'east offset (arcsec)',ha='center',fontsize=9);f.tight_layout(rect=(.01,.08,1,.98));f.savefig(os.path.join(OUT,name));plt.close(f)
def accuracy():
    A=R['astrometry_2025'];mo=[m for m in a.MO if m!='Perdita'];V=[]
    for v in R['holdout'].values():
        if v['n_in_median']>=3:V.append((v['date'],v['n_in_median'],{K:[r for m,r in v['models'][K]['resid_mas'].items() if m!='Perdita'] for K in('ura115','ura184')},{K:v['models'][K]['median_mas_without_perdita'] for K in('ura115','ura184')}))
    for w,d in(('2025-02','2025-02-02'),('2025-10','2025-10-07')):V.append((d,len(mo),{K:[A[m][w][K+'_mas'] for m in mo] for K in('ura115','ura184')},{K:A['medians_10_moons_without_perdita'][w][K+'_mas'] for K in('ura115','ura184')}))
    V.sort(key=lambda v:v[0]);V=[q for q in V if q[0]!='2026-10-08 A full']+[q for q in V if q[0]=='2026-10-08 A full'];V=sorted(V,key=lambda q:q[0][:10]) # one column per visit, so close dates cannot overlap
    f,ax=plt.subplots(1,2,figsize=(12,5.2),gridspec_kw=dict(width_ratios=[1.75,1]));x=np.arange(len(V))
    for K,c,l,mk,d in(('ura115',C1,'JPL 2019 kernel (ura115)','o',-.17),('ura184',C2,'JPL 2025 kernel (ura184, current)','s',.17)):
        for i,q in enumerate(V):ax[0].plot([i+d]*len(q[2][K]),np.maximum(q[2][K],1.2),mk,c=c,ms=3.5,alpha=.4,mew=0)
        ax[0].plot(x+d,[q[3][K] for q in V],mk,c=c,mfc='white',ms=8,mew=1.8,label=l)
    y=[q[0][:4] for q in V]
    for i in range(1,len(V)):
        if y[i]!=y[i-1]:ax[0].axvline(i-.5,c='0.8',lw=1)
    ax[0].set_xticks(x,[f"{q[0][5:10]}{q[0][10:].replace(' A','\nA')}\n{q[1]} moons" for q in V],fontsize=7.5)
    for u in sorted(set(y)):k=[i for i,v in enumerate(y) if v==u];ax[0].text(np.mean(k),1900,u,ha='center',fontsize=9)
    ax[0].set_yscale('log');ax[0].set_ylim(1,2900);ax[0].set_xlabel('visit (month and day) and number of moons in the median');ax[0].set_ylabel('position error (mas)');ax[0].set_title('Each visit: moons (small) and median (large), Perdita left out',fontsize=10)
    ms=sorted(a.MO,key=lambda m:A[m]['2025-10']['ura184_mas']);yy=np.arange(len(ms))
    for K,c,d in(('ura115',C1,-.18),('ura184',C2,.18)):ax[1].barh(yy+d,[A[m]['2025-10'][K+'_mas'] for m in ms],.34,color=c)
    ax[1].set_yticks(yy,ms);ax[1].set_xlabel('median position error, 7 October 2025 (mas)');ax[1].set_title('Moon by moon',fontsize=10);h,l=ax[0].get_legend_handles_labels();f.legend(h,l,loc='lower center',ncol=2,frameon=False);f.tight_layout(rect=(0,.06,1,1));f.savefig(os.path.join(OUT,'fig2_kernel_errors.png'));plt.close(f)
def newmoon():
    U=R['s2025u1'];f,ax=plt.subplots(2,2,figsize=(10,7),gridspec_kw=dict(width_ratios=[1,2]))
    for i,(w,l) in enumerate((('2025-02','2 February 2025'),('2025-10','7 October 2025'))):
        q=U[w];e=u1.Epoch(w);g=np.arange(-9,10)*.03;X,Y=[v.ravel() for v in np.meshgrid(g,g)];th=np.radians([q['theta_deg']])
        def xy(k,u):x,y=e.orbit_xy(k,np.array([q['a_km']]),th,u);return x+X,y+Y
        P,W=e.photo(xy);z=e.score(P,W,.3).reshape(19,19);s0=q['target']['score'];assert abs(z[9,9]-s0)<.02*s0 # the centre of the map is the quoted score
        im=ax[i,0].imshow(z,origin='lower',extent=[g[0]-.015,g[-1]+.015]*2,vmin=-5,vmax=22,cmap='gray_r');ax[i,0].plot(0,0,'+',c=C1,ms=9,mew=1.4);ax[i,0].set_title(f'{l}: score {s0:.1f} at the cross',fontsize=9);ax[i,0].set_xlabel('east offset (arcsec)');ax[i,0].set_ylabel('north offset (arcsec)');f.colorbar(im,ax=ax[i,0],label='score',shrink=.85)
        wr=lambda v:(np.asarray(v)+180)%360-180;c0=np.array(q['fixed_radius_controls']);ph=wr(np.arange(4,357.));k=c0!=0;ax[i,1].plot(ph[k],c0[k],'.',c='0.65',ms=4,label='same radius, other longitudes');T=[t for t in q['trials_55000_58500'] if not t['target'] and t['score']>-90];ax[i,1].plot(wr([t['theta_deg']-q['theta_deg'] for t in T]),[t['score'] for t in T],'d',c='0.25',mfc='white',ms=5,label='controls with radius and longitude searched like the target')
        ax[i,1].plot(0,s0,'o',c=C1,ms=8);ax[i,1].annotate('S/2025 U1',(0,s0),(9,-3),textcoords='offset points',color=C1);j=q['jpl_minus_target_longitude_deg'];sj=q['jpl_forced']['score'];ax[i,1].plot(j,sj,'s',c=C2,ms=7,mfc='white',mew=1.8)
        t=f"JPL track: score {sj:.1f}, {q['jpl_separation_arcsec']*1e3:.1f} mas from the moon" if i==0 else f"JPL track: score {sj:.1f}, {q['jpl_separation_arcsec']:.2f} arcsec\nfrom the moon, longitude {j:.1f} deg"
        ax[i,1].annotate(t,(j,sj),(14,2) if i==0 else (-172,13.5),textcoords='offset points' if i==0 else 'data',color=C2,fontsize=8.5,arrowprops=None if i==0 else dict(arrowstyle='-',color=C2,lw=.8));ax[i,1].set_xlim(-184,184);ax[i,1].set_ylim(-9.5,25);ax[i,1].set_xlabel('longitude from the moon along its orbit (deg)');ax[i,1].set_ylabel('score');ax[i,1].set_title(l,fontsize=9)
    h,l=ax[0,1].get_legend_handles_labels();f.legend(h,l,loc='lower center',ncol=2,frameon=False,fontsize=8.5);f.tight_layout(rect=(0,.04,1,1));f.savefig(os.path.join(OUT,'fig3_s2025u1.png'));plt.close(f)
def perdita():
    J=R['perdita_libration']['jwst'];D=a.js('perdita_kernels_2000_2028.json');f,ax=plt.subplots(figsize=(8.4,4.8));yr=lambda jd:2000+(np.asarray(jd)-2451545)/365.25;ref=lambda t:J['ref_longitude_deg']+float(J['ref_rate'])*(t-float(J['ref_jd']))
    for K,c,l in(('ura115',C1,'JPL 2019 kernel (ura115)'),('ura184',C2,'JPL 2025 kernel (ura184, current)')):
        t=np.array(D[K]['jd_tdb']);x=np.array(D[K]['xyz']);v=(np.degrees(np.arctan2(x@a.V_,x@a.U_))-ref(t)+180)%360-180;k=(t>2459700)&(t<2461900);ax.plot(yr(t[k]),v[k],c=c,lw=1.4,label=l+', every 10 days');ax.plot(yr(J['jd']),J[K+'_deviation_deg'],'o' if K=='ura115' else 's',mec=c,mfc='white',mew=1.6,ms=6)
    t=np.linspace(2459700,2461900,400);P=2*np.pi*(t-2460000)/1805-np.radians(J['phase_deg']);ax.plot(yr(t),J['amplitude_deg']*np.cos(P),'--',c='0.3',label='JWST fit with the 1805 day period of ura115');ax.errorbar(yr(J['jd']),J['deviation_deg'],J['err_deg'],fmt='o',c='k',ms=5.5,capsize=2,label='JWST');i=J['dates'].index('2026-10-08 A sub');y=J['ura184_deviation_deg'][i];ax.annotate(f'{y:.1f} deg',(yr(J['jd'][i]),y),(-8,8),textcoords='offset points',ha='right',color=C2,fontsize=8.5)
    ax.set_ylim(-9,32);ax.set_xlabel('year');ax.set_ylabel('Perdita, longitude from one constant rate (deg)');ax.legend(frameon=False,ncol=2,loc='upper left',fontsize=8.5);f.tight_layout();f.savefig(os.path.join(OUT,'fig4_perdita_longitude.png'));plt.close(f)
def frames():
    Z=np.load(os.path.join(ROOT,'raw_inputs','frames_2026A.npz'));f,ax=plt.subplots(1,2,figsize=(10.6,5.7));off={(2,'Juliet'):(-78,22),(2,'Portia'):(22,-32),(2,'Cupid'):(-38,-3)};lead=dict(arrowstyle='-',color='k',lw=.8,shrinkB=0)
    for x,i in zip(ax,(1,2)):
        A=gaussian_filter(np.nan_to_num(Z[f'im{i}']),1.);s=1.4826*np.median(np.abs(A));x.imshow(A/s,origin='lower',vmin=-3,vmax=18,cmap='gray_r')
        for m,q in zip(a.MO,Z[f'px{i}']):
            for (u,v),c,k in((q[:2],C1,'o'),(q[2:],C2,'s')):
                if 0<u<319 and 0<v<319:x.plot(u,v,k,mec=c,mfc='none',ms=11,mew=1.5)
            if 0<q[0]<319 and 0<q[1]<319:x.annotate(m,q[:2],off.get((i,m),(8,-3)),arrowprops=lead if (i,m) in((2,'Juliet'),(2,'Portia')) else None,textcoords='offset points',fontsize=8,bbox=dict(fc='white',ec='none',alpha=.7,pad=.6))
        x.set_xlim(-6,325);x.set_ylim(-14,325);x.set_facecolor('0.93');x.set_xlabel('detector column (pixel)');x.set_ylabel('detector row (pixel)')
    h=[plt.Line2D([],[],marker='o',ls='',mec=C1,mfc='none',ms=9,mew=1.6),plt.Line2D([],[],marker='s',ls='',mec=C2,mfc='none',ms=9,mew=1.6)];f.legend(h,['JPL 2019 kernel (ura115)','JPL 2025 kernel (ura184, current)'],loc='lower center',ncol=2,frameon=False);f.suptitle('Uranus, 8 October 2026: two JWST exposures, no position adjustment',fontsize=11);f.tight_layout(rect=(0,.09,1,1));f.savefig(os.path.join(OUT,'fig5_oct2026_frames.png'));plt.close(f)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);w='08975005001'
    stamps('fig1_oct2026_stamps.png',[f'{w}|{m}' for m in('Perdita','Cupid','Mab','Rosalind','Puck','Belinda')],3,2.4,'JWST NIRCam F140M, 8 October 2026: where the moons are and where JPL puts them',(9,6.9))
    accuracy();frames();newmoon();perdita()
