"""Each case alters a copy of the bundle, writes a fresh manifest (unless marked) and runs the verifier without its pinned input hashes, so only the checks of meaning and the rebuild can catch it.
Cases that edit results.json also write a matching report. A1 to A8 are the eight changes that passed the Round 1 verifier. Optional arguments: names of the cases to run."""
import os,shutil,subprocess,sys,tempfile,json,time,concurrent.futures as cf
import numpy as np
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));I='/raw_inputs/'
def js(n,f):
    def g(r):
        with open(r+n,encoding='utf8') as h:d=json.load(h)
        f(d)
        with open(r+n,'w',encoding='utf8',newline='\n') as h:json.dump(d,h,indent=1,sort_keys=True);h.write('\n')
        if n==RES:subprocess.run([sys.executable,'-B',r+'/scripts/report.py',r+RES,r+REP],check=True,capture_output=True) # the forger also renews the report
    return g
def nz(n,f):
    def g(r):
        with np.load(r+I+n) as z:d={k:z[k].copy() for k in z.files}
        f(d);np.savez_compressed(r+I+n,**d)
    return g
def tx(names,a,b,k=-1):
    def g(r):
        for n in names:
            with open(r+n,encoding='utf8') as h:s=h.read()
            assert a in s,(n,a)
            with open(r+n,'w',encoding='utf8',newline='\n') as h:h.write(s.replace(a,b,k))
    return g
REP,TPL,RES='/REPORT.md','/scripts/REPORT.template.md','/results.json'
def horizons_empty(r):
    for w in('2025-02','2025-10'):
        p=r+I+f'horizons_75052_{w}.txt'
        with open(p,encoding='utf8') as h:s=h.read()
        with open(p,'w',encoding='utf8') as h:h.write(s.split('$$SOE')[0]+'$$SOE\n$$EOE'+s.split('$$EOE')[1])
def horizons_shift(r):
    p=r+I+'horizons_75052_2025-10.txt'
    with open(p,encoding='utf8') as h:s=h.read()
    a,b=s.split('$$SOE\n');b,c=b.split('$$EOE');l=[x.split(',') for x in b.splitlines()];q=[x[1:] for x in l];l=[[x[0]]+q[(i+10)%len(q)] for i,x in enumerate(l)]
    with open(p,'w',encoding='utf8') as h:h.write(a+'$$SOE\n'+'\n'.join(','.join(x) for x in l)+'\n$$EOE'+c)
def controls(d):u=d['s2025u1']['2025-10'];c=u['fixed_radius_controls'];i=int(np.argmax([x if x else -99 for x in c]));u['fixed_radius_controls']=[x if k==i else 0 for k,x in enumerate(c)]
def target(d):d['s2025u1']['2025-10']['target'].update(score=0.,flux_dn_s=0.)
def near(d,keep):
    """zero the residual pixels on (or off) the moon's October track"""
    sys.path.insert(0,R+'/scripts');import u1
    e=u1.Epoch('2025-10',mask_ophelia=False);y,x=np.mgrid[:e.q.shape[1],:e.q.shape[2]];py,px=e.pix(np.arange(e.n),*e.orbit_xy(np.arange(e.n),np.array([56347.]),np.radians([71.64]),np.zeros(1)))
    for k in range(e.n):m=np.hypot(y-py[k,0,0],x-px[k,0,0])<8;q=d['q'][k];q[(m if not keep else ~m)&(q>-32767)]=0
K='naif_kernel_positions.json'
def shift_kernel(d):
    for v in d['ura184|08975005001|727']['xyz']:v[0]+=3000
def cut(d):
    for k in('jd_tdb','xyz'):d['ura184'][k]=d['ura184'][k][:850]
def span(d):
    for k,v in d.items():
        if 'round1_span' in v:v['round1_span']=[v['jd_tdb'][0],v['jd_tdb'][-1]]
def cen(d):
    for v in d['2025-10|Mab']:v[1]+=.05
def put(p,v):
    def f(d):
        for k in p[:-1]:d=d[k]
        d[p[-1]]=v
    return f
def fig(r):shutil.copy(r+'/figures/fig4_perdita_longitude.png',r+'/figures/fig3_s2025u1.png')
def gone(r):os.remove(r+I+'holdout_meta.json')
def net(r):
    with open(r+'/scripts/analyze.py','a') as h:h.write('\nimport socket\n')
def nan(r):
    with open(r+I+'holdout_images.json') as h:s=h.read()
    with open(r+I+'holdout_images.json','w') as h:h.write(s.replace('4','NaN',1))
G='gate_v0_prior_art.json';Q=['round2_refresh','primary_sources','zenodo_24730281','quote'];U=['s2025u1','2025-10'];J=['perdita_libration','jwst']
CASES=[('A1 Perdita seam moved by 20000 km',nz('ura184_seam_states.npz',lambda d:d['725_after'].__iadd__(np.array([20000.,0,0]))),1),
('A2 Horizons tables emptied',horizons_empty,1),('A3 frame im1 set to zero',nz('frames_2026A.npz',lambda d:d['im1'].__setitem__(np.isfinite(d['im1']),0)),1),
('A4 prior art says 2026 was tested',js(I+G,put(Q,'Post-2023 positions untested: The 2025 JWST control failed and 2026 was tested.')),1),('A5 report says 999 mas',tx([REP],'by a median 109 mas','by a median 999 mas'),1),
('A6 352 of 353 October controls set to zero',js(RES,controls),1),('A7 October target set to zero',js(RES,target),1),('A8 kernel centre 7 changed to 799',js(I+K,put(['ura184|2025-10|726','center'],799)),1),
('B1 October JPL score set to +12',js(RES,put(U+['jpl_forced','score'],12.)),1),('B2 best matched control lowered',js(RES,put(U+['summary','control_max'],1.)),1),('B3 October pixels off the moon track set to zero',nz('u1pix_nrcb1_2025-10.npz',lambda d:near(d,True)),1),
('B4 October pixels on the moon track set to zero',nz('u1pix_nrcb1_2025-10.npz',lambda d:near(d,False)),1),('B5 October integrations in reverse order',nz('u1pix_nrcb1_2025-10.npz',lambda d:d.__setitem__('q',d['q'][::-1])),1),('B6 Horizons track shifted by 100 minutes',horizons_shift,1),
('B7 Mab centroids shifted by 50 mas',js(I+'jwst_centroids.json',cen),1),('B8 Cupid in ura184 moved by 3000 km',js(I+K,shift_kernel),1),('B9 frozen orbit altered',js(I+'frozen_two_epoch_orbits.json',lambda d:d['Perdita']['q'].__setitem__(1,d['Perdita']['q'][1]+1)),1),
('B10 Cupid stamp of 2026 rolled by 6 pixels',nz('holdout_stamps.npz',lambda d:d.__setitem__('08975005001|Cupid',np.roll(d['08975005001|Cupid'],6,1))),1),('B11 image counts all set to 4',nz('holdout_counts.npz',lambda d:[v.fill(4) for v in d.values()]),1),('B12 round 1 loss of 698 rows hidden',js(I+K,span),1),
('B13 ura184 series ends in 2023',js(I+'perdita_kernels_2000_2028.json',cut),1),('B14 ledger total changed in results',js(RES,put(['astrometry_2025','ledger','total','used'],3110)),1),('B15 old six point chi square put back',js(RES,put(J+['sensitivity','errors_0p7_deg_seven_points','chi2'],18.8)),1),
('B16 one period alias removed',js(RES,lambda d:d['s2025u1']['aliases'].pop(0)),1),('B17 claim 1 number replaced in template and report',lambda r:(tx([TPL],'{{astrometry_2025/medians_10_moons_without_perdita/2025-02/ura184_mas:.0f}} mas in February','999 mas in February')(r),tx([REP],'109 mas in February','999 mas in February')(r)),1),
('B18 claim 3 raised to S and E3 in template and report',tx([TPL,REP],'`B · E2 · [OBJ]`','`S · E3 · [OBJ]`'),1),('B19 prior art quote changed in template and report',tx([TPL,REP],'2026 was not tested','2026 was fully covered'),1),('B20 figure 3 replaced by figure 4',fig,1),
('B21 network import added',net,1),('B22 en dash in the report',tx([TPL,REP],'2 Feb 2025','2'+chr(0x2013)+'3 Feb 2025',1),1),('B23 NaN in an input table',nan,1),('B24 input deleted, manifest not renewed',gone,0),('B25 report edited, manifest not renewed',tx([REP],'Uranus','Neptune',1),0),
('B26 A sub denominator changed',js(RES,put(['holdout','08975005001','n_in_median'],6)),1),('B27 JPL longitude set to +179',js(RES,put(U+['jpl_minus_target_longitude_deg'],179.)),1),('B28 residual pixels of February doubled',nz('u1pix_nrcb1_2025-02.npz',lambda d:d.__setitem__('q',np.where(d['q']>-32767,np.clip(d['q'].astype(int)*2,-32000,32000),d['q']).astype('i2'))),1)]
def run(c):
    n,f,h=c;t0=time.time()
    with tempfile.TemporaryDirectory() as t:
        r=os.path.join(t,'b').replace(os.sep,'/');shutil.copytree(R,r,ignore=shutil.ignore_patterns('__pycache__'));f(r);v=[sys.executable,'-B',r+'/scripts/verify_bundle.py'];e=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
        if h:subprocess.run(v+['--write-manifest'],check=True,capture_output=True)
        q=subprocess.run(v+['--no-pins','--quick'],capture_output=True,text=True,env=e);o=q.stdout.strip().splitlines();return n,q.returncode,(o[-1] if o else q.stderr[-100:])[:140],time.time()-t0
if __name__=='__main__':
    S=[c for c in CASES if len(sys.argv)<2 or c[0].split()[0] in sys.argv[1:]];bad=0
    with cf.ThreadPoolExecutor(8) as ex:
        for n,c,m,s in ex.map(run,S):ok=c==1 and m.startswith('FAIL');bad+=not ok;print('REJECTED' if ok else 'ACCEPTED (BAD)',n,'|',m,f'| {s:.0f} s',flush=True)
    print(f'{len(S)-bad} of {len(S)} rejected');sys.exit(bool(bad))
