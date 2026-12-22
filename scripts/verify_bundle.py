"""Verifies the bundle in five layers: files, code, raw inputs (meaning, not only hashes), claims, and a cold rebuild of results, report and figures from nothing with 1 and 4 threads.
Options: --write-manifest; --no-pins (skip the raw input hashes stored below, so that the tamper suite tests the checks of meaning); --quick (one thread only)."""
import hashlib,os,sys,subprocess,tempfile,ast,json
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));sys.path.insert(0,os.path.join(R,'scripts'))
PINS={
 'raw_inputs/frames_2026A.npz':'2f669e1b3e0dde4b5c754f3253d32dca07a2542af6670fccc6a42de920b392a9',
 'raw_inputs/frozen_two_epoch_orbits.json':'12911a25085f49d03b8177a23d76e61fc148e0986b31e2a56a44d750a6b12c0d',
 'raw_inputs/gate_v0_prior_art.json':'435e029cb772ce31035a0d29a49c909039a542e1942120026362858c013e0ef1',
 'raw_inputs/holdout_counts.npz':'9f6f9a616e4b0d329fe5a8b40b4931c7e80c4153abce8bdf271b73756a0efd33',
 'raw_inputs/holdout_images.json':'2c4995f6a23ff62fe3870e0369d0b92704f07edb0eb212b876e36e24c2aef569',
 'raw_inputs/holdout_meta.json':'6a8e2c6d8abaceb50a7b6fbe8178c6749768b7c2e658abdbda9ab3eb78cbeaee',
 'raw_inputs/holdout_stamps.npz':'c13f3a3c448fbbf41d1d8c7f2244b6dbcbb455900a96b707cea914a738454dd8',
 'raw_inputs/horizons_75052_2025-02.txt':'d31b78239076687c2e5774629804aaf058879c55b05d990d25bc6bc8cc8e30b1',
 'raw_inputs/horizons_75052_2025-10.txt':'152465d0b3f5e325da4368535b0b4f621f7d0a3ba034b273ac59b1759a27d2f3',
 'raw_inputs/horizons_jwst.json':'eb33afcb9ff11ce2ab86d6c72b78809be40d4d2a9c8db2038258ef311e1e1c10',
 'raw_inputs/jwst_centroids.json':'453d9b65ac4b4cd36160822f996c6dcf5c350ac8744e1c18574eec4035844f0e',
 'raw_inputs/naif_kernel_positions.json':'a4c0082827e995ff31f8888a2a6cf1323d337864e59c99c4e2dcd7bf36072f12',
 'raw_inputs/perdita_kernels_2000_2028.json':'699a05a32ed095553861d287a2d3da12305cdfbefaddfafa899bd940e9f69e36',
 'raw_inputs/round1_perdita_points.json':'fe4cf9c23e27d40d7b6623942630d6ac6c03f4ee9e59115ddc641da5313e29e9',
 'raw_inputs/u1pix_nrcb1_2025-02.npz':'a71b565a049d40fe986c121c195cf1e96626a3b4c50ecc1a247ac4759cca0737',
 'raw_inputs/u1pix_nrcb1_2025-10.npz':'f8945f3cff1ff70786038e176ee10c98fee31cd5e9740b967ba557a3806545a8',
 'raw_inputs/u1pix_nrcblong_2025-02.npz':'52fdd00c5de9926ecb89d1626784d769d068749105545c27520eda10e33ffd19',
 'raw_inputs/u1pix_nrcblong_2025-10.npz':'1aec403f08c97b5a0cc66ff0fe32014b7344d2ecd1d8f25f429876426fc5fd8a',
 'raw_inputs/ura184_seam_states.npz':'6ea2a897ffeca2c00e595d40ff39c238c609581588e85d309095cd0ce67b640e',
}
class Bad(Exception):pass
def need(c,m):
    if not c:raise Bad(m)
def read(p):
    with open(os.path.join(R,p),'rb') as f:return f.read()
sha=lambda p:hashlib.sha256(read(p)).hexdigest()
def files():
    for d,s,f in os.walk(R):
        s[:]=sorted(q for q in s if q!='__pycache__')
        for n in sorted(f):
            p=os.path.relpath(os.path.join(d,n),R).replace(os.sep,'/')
            if p!='manifest.sha256':yield p
def layer_files():
    M=dict(reversed(l.split('  ',1)) for l in read('manifest.sha256').decode().splitlines());F=list(files());need(set(F)==set(M),'file list differs: '+str(sorted(set(F)^set(M)))[:200])
    for p in F:need(sha(p)==M[p],'hash '+p)
    return F
def layer_code(F):
    bad={'urllib','requests','socket','http','httpx','aiohttp','ftplib','astroquery'}
    def no_const(c):raise Bad('JSON constant '+c)
    for p in F:
        if p.endswith('.py'):
            for n in ast.walk(ast.parse(read(p).decode('utf8'))):
                q=[a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or ''] if isinstance(n,ast.ImportFrom) else [];need(not any(x.split('.')[0] in bad for x in q),'network import '+p)
        if p.endswith('.json'):json.loads(read(p).decode('utf8'),parse_constant=no_const)
        if p.endswith(('.md','.py','.json')):t=read(p).decode('utf8');need(not any(chr(c) in t or '\\u%x'%c in t for c in(0x2013,0x2014)),'dash '+p)
def layer_inputs(pins):
    import numpy as np,core as c,u1
    if pins:
        need(set(PINS)=={p for p in files() if p.startswith('raw_inputs/')},'pinned input list')
        for p,h in PINS.items():need(sha(p)==h,'pinned input '+p)
    need(sha('raw_inputs/frozen_two_epoch_orbits.json')=='12911a25085f49d03b8177a23d76e61fc148e0986b31e2a56a44d750a6b12c0d','frozen orbit file')
    # Horizons text: parsed, and its offsets rebuilt from its own right ascension and declination and the planet position
    for w in c.EP:
        h=u1.horizons_table(w);U=c.HZ[f'{w}|Uranus'];k=(h[:,0]>=U[0,0])&(h[:,0]<=U[-1,0]);need(k.sum()>=30,'Horizons coverage '+w);p=c.pos(w,'Uranus',h[k,0]);x,y=(h[k,1]-p[:,0])*np.cos(np.radians(h[k,2]))*3600,(h[k,2]-p[:,1])*3600;need(np.hypot(x-h[k,3],y-h[k,4]).max()<.01,'Horizons offsets do not match its coordinates '+w)
        r=np.hypot(h[:,3],h[:,4]);need(3.<r.min() and r.max()<4.5,'Horizons orbit size '+w)
    # kernels: centre, coverage, agreement with Horizons
    for k,v in c.KER.items():need(v['center']==7 and len(v['jd_tdb'])==len(v['xyz']),'kernel centre '+k);r=np.linalg.norm(np.array(v['xyz']),axis=1);need((r.max()<2000) if k.endswith('|799') else (4.9e4<r.min() and r.max()<1.0e5),'kernel distance '+k)
    for w in c.EP:
        for m in c.MO:
            T=c.HZ[f'{w}|Uranus'][:,0];k=np.array(c.KER[f'ura184|{w}|{c.ID[m]}']['jd_tdb']);te=T+c.TT-c.HZ[f'{w}|Uranus'][:,3]*c.AU/c.C/86400;T=T[(te>k[0]+.002)&(te<k[-1]-.002)];need(len(T)>=40,'kernel coverage');x,y,_=c.kernel('ura184',w,m,T);a,b=c.horizons_off(w,m,T);need(np.hypot(x-a,y-b).max()<5e-4,f'ura184 bytes against Horizons {w} {m}')
    D=c.js('perdita_kernels_2000_2028.json')
    for K in('ura115','ura184'):t=np.array(D[K]['jd_tdb']);need(D[K]['center']==7 and t[0]<=2451546 and t[-1]>=2462100 and len(t)==1060 and np.allclose(np.diff(t),10),'long kernel series '+K)
    with np.load(os.path.join(c.RAW,'ura184_seam_states.npz')) as z:
        need(float(z['et_seam'])==788961600.,'seam epoch')
        for b in(706,707,708,709,710,711,712,713,714,715,725,726,727):
            A,B=z[f'{b}_before'],z[f'{b}_after'];need(z[f'{b}_center'].tolist()==[7,7],'seam centre');need(np.linalg.norm(A[0]-B[0])*1e3<1.,f'seam mismatch {b}: {np.linalg.norm(A[0]-B[0]):.1f} km')
            for q in(A,B):r=np.linalg.norm(q,axis=1);need(len(q)==601 and np.ptp(r)/r.mean()<.06,f'seam arc {b}')
    # image frames behind figure 5
    with np.load(os.path.join(c.RAW,'frames_2026A.npz')) as z:
        for i in range(4):a=z[f'im{i}'];g=np.isfinite(a);need(g.sum()>90000 and len(np.unique(a[g]))>50000 and (a[g]==0).mean()<.05,f'frame im{i} has no real pixels')
    for w in c.EP:
        for d in('nrcb1','nrcblong'):
            with np.load(os.path.join(c.RAW,f'u1pix_{d}_{w}.npz')) as z:q=z['q'];g=q>-32767;fz=(q[g]==0).mean();need(fz<.03,f'residual pixels {d} {w}: {100*fz:.0f} percent are zero');s=np.array([1.4826*np.median(np.abs(a[b])) for a,b in zip(q,g)]);need(20<s.min() and s.max()<400,f'residual pixel scatter {d} {w}');need(np.all(np.diff(z['T'])>0),'integration times')
    # prior art
    G=c.js('gate_v0_prior_art.json');z=G['round2_refresh']['primary_sources'];need(z['zenodo_24730281']['quote']=='Post-2023 positions untested: The 2025 JWST control failed and 2026 was not tested.' and z['zenodo_24730281']['page']==10,'prior art quote');need(z['jpl_mean_elements']['period_days']=='0.4201' and 'XXVIII' in z['mpec_2026_f170']['title'] and z['cbet_5593']['radius_km']=='56250 +/- 250','primary sources');need('was tested' not in json.dumps(G) and len(G['round2_refresh']['limits'])>=4,'prior art statement')
def layer_claims():
    import numpy as np,report
    V=json.loads(read('results.json'));t=read('REPORT.md').decode('utf8');need(t==report.render(V),'REPORT.md differs from results.json');A=V['astrometry_2025'];M=A['medians_10_moons_without_perdita'];H=V['holdout'];P=V['perdita_libration'];J=P['jwst'];U=V['s2025u1'];sb,fl='08975005001','08975006001'
    # rows
    L=A['ledger'];need(all(l['raw']==l['excluded_neighbour']+l['excluded_kernel_coverage']+l['used']==l['excluded_neighbour']+l['round1_excluded_kernel_coverage']+l['round1_used'] for l in L.values()),'2025 ledger');need((L['total']['raw'],L['total']['excluded_neighbour'],L['total']['round1_excluded_kernel_coverage'],L['total']['round1_used'],L['total']['used'])==(3110,256,698,2156,2854),'2025 ledger totals')
    h=V['holdout_ledger'];need(h['pairs']==99==h['measured']+h['no_peak']+h['outside_images']+h['moons_too_close'] and h['measured']==sum(q['status']=='measured' for v in H.values() for q in v['moons'].values()),'holdout ledger')
    # claim 1
    a=[M['2025-02'],M['2025-10']];b=[H[sb]['models'],H[fl]['models']];f=[f"{x['ura184_mas']:.0f}" for x in a]+[f"{x['ura184']['median_mas_without_perdita']:.0f}" for x in b];g=[f"{x['ura115_mas']:.0f}" for x in a]+[f"{x['ura115']['median_mas_without_perdita']:.0f}" for x in b]
    need(f'by a median {f[0]} mas in February 2025, {f[1]} mas in October 2025, and {f[2]} and {f[3]} mas in two visits of October 2026. The 2019 kernel (ura115) misses by {g[0]}, {g[1]}, {g[2]} and {g[3]} mas.' in t,'claim 1 numbers in the report')
    need(all(float(x)>2*float(y) for x,y in zip(f,g)) and all(float(x)>100 for x in f),'claim 1: ura184 must be the worse kernel after 2024');need((H[sb]['n_measured'],H[sb]['n_in_median'],H[fl]['n_measured'],H[fl]['n_in_median'])==(6,5,4,3),'2026 denominators');need(sorted(H[sb]['images_per_measured_moon'].values())==[1,1,2,2,2,2] and set(H[fl]['images_per_measured_moon'].values())=={1},'2026 image counts')
    for w in(sb,fl):
        O=H[w]['offset_sensitivity'];need(all(O['ura184'][k]>4*O['ura115'][k] for k in('fitted_median','leave_one_out','mean_offset','frozen_fit_offset','no_offset')) and abs(O['ura184']['threshold_6_sigma']-O['ura184']['fitted_median'])<1,'pointing sensitivity')
    need(all(H[w]['models']['ura115']['median_mas_without_perdita']<13 for w in H if w[:5] in('02739','02768')),'2023 and 2024 agreement of ura115');need(A['ura184_minus_horizons_max_mas']['799']<.2,'Horizons agreement');s=V['ura184_seam_2025'];need(s['largest_mismatch_m']<1 and s['largest_rate_change_deg_per_day']<.001,'seam')
    # claim 2
    S=J['sensitivity'];q=P['round1_seven_points'];need(J['n_points']==7 and J['uniform']['dof']==5 and J['uniform']['chi2']>150 and J['wobble_1805']['chi2']<8,'Perdita chi square');need(all(S[k]['p']<.005 for k in S) and S['errors_0p7_deg_seven_points']['dof']==5,'Perdita sensitivity test');need(abs(q['errors_0p7_deg']['chi2']-22.697)<.05 and abs(q['uniform']['chi2']-204.965)<.3 and abs(q['wobble_1805']['chi2']-4.178)<.02,'referee values for the seven points');need('18.8' not in t,'withdrawn six point statistic');need(P['ura115']['amplitude_at_1805_d_deg']>4 and P['ura184']['amplitude_at_1805_d_deg']<.01 and P['ura184']['last_year']>28.9+2000,'kernel wobble');need(abs(J['round1_coverage']['ura184_deviation_october_2026_A_sub_deg']-16.45)<.1,'ura184 longitude in figure 4')
    # claim 3
    for w,sep in(('2025-02',.0557),('2025-10',8.139)):
        u=U[w];c=np.array(u['fixed_radius_controls']);z=c[c!=0];T=u['trials_55000_58500'];k=[x['score'] for x in T if not x['target']];y=u['score_by_sub_exposures'];need(len(c)==353 and len(z)==u['fixed_radius_summary']['with_coverage']>=250 and len(np.unique(z))>200 and z.std()>1 and abs(z.max()-u['fixed_radius_summary']['max'])<.01,'control distribution '+w)
        need(len(T)==36 and len(k)==35 and abs(max(k)-u['summary']['control_max'])<.01 and sum(x!=0 for x in k)>=20,'matched controls '+w);need(u['target']['score']>15 and u['target']['score']>1.5*max(k) and u['summary_wide']['controls_at_or_above_target']==0 and u['target']['integrations_positive']>.8*u['target']['integrations_used'],'target against controls '+w);need(max(abs(y[m]/y['9']-1) for m in('3','5','7'))<.01,'score depends on sampling '+w);need(abs(u['jpl_separation_arcsec']-sep)<.02 and .95<u['injection_recovered_fraction']['median']<1.03 and u['horizons_rows']==73,'JPL separation or injection '+w)
        need(u['long_wave_forced']['controls_at_or_above']==0,'second detector '+w)
    u=U['2025-10'];need(u['jpl_forced']['score']<0 and u['jpl_best_in_matched_box']['score']<.3*u['target']['score'] and u['jpl_forced']['integrations_used']==60,'October JPL track');need(abs(u['jpl_minus_target_longitude_deg']+178.6)<.3,'JPL longitude');al=U['aliases'];need([x['revolutions'] for x in al]==list(range(606,620)) and [x['revolutions'] for x in al if x['central_nine']]==list(range(609,618)) and al[0]['period_days']=='0.40789' and al[-1]['period_days']=='0.39932','aliases');need(1.3<U['flux_ratio_october_over_february']<1.8,'flux ratio')
    need(f"Its score is {u['target']['score']:.1f}. The best of 35 control tracks, searched in the same way, reaches {u['summary']['control_max']:.1f}. The position JPL gives for that date is {u['jpl_separation_arcsec']:.1f} arcsec away and scores {u['jpl_forced']['score']:.1f}." in t,'claim 3 numbers in the report')
    for m in('| 1 |','| 2 |','| 2b |','| 3 |'):
        l=[x for x in t.splitlines() if x.startswith(m)][0];need(l.endswith({'| 1 |':'`A · E2 · [INFRA]` |','| 2 |':'`A · E2 · [PHYS]` |','| 2b |':'`B · E1 · [PHYS]` |','| 3 |':'`B · E2 · [OBJ]` |'}[m]),'tier of claim '+m)
    for x in('"Post-2023 positions untested: The 2025 JWST control failed and 2026 was not tested."','EXTERNAL_PENDING','I do not claim to be first','Uranus XXVIII','P = 0.4201 days','prints 0.4210','These scores are not Gaussian significances','sensitivity test'.capitalize()):need(x in t,'missing statement: '+x)
def layer_replay(quick):
    names=['results.json','REPORT.md']+['figures/'+f for f in sorted(os.listdir(os.path.join(R,'figures')))];need(len(names)==7,'five figures')
    with tempfile.TemporaryDirectory() as t:
        ps=[]
        for n in(('1',) if quick else ('1','4')):
            o=os.path.join(t,n);os.makedirs(o);e=dict(os.environ,OMP_NUM_THREADS=n,OPENBLAS_NUM_THREADS=n,MKL_NUM_THREADS=n,NUMEXPR_NUM_THREADS=n,MPLCONFIGDIR=os.path.join(t,'mpl'+n));a=[os.path.join(R,'scripts','build.py'),o] if not quick else [os.path.join(R,'scripts','analyze.py'),os.path.join(o,'results.json')];ps.append((n,o,subprocess.Popen([sys.executable,'-B','-W','error::RuntimeWarning','-W','error::DeprecationWarning']+a,env=e,stdout=subprocess.PIPE,stderr=subprocess.PIPE)))
        for n,o,p in ps:
            er=p.communicate()[1];need(p.returncode==0,f'rebuild {n} thread: '+er.decode(errors='replace').strip()[-160:]);need(not er.strip(),f'rebuild {n} thread wrote to stderr')
            for f in names[:1] if quick else names:
                with open(os.path.join(o,f),'rb') as h:need(h.read()==read(f),f'rebuild {n} thread differs: {f}')
            if quick:
                os.makedirs(os.path.join(o,'figures'));q=subprocess.run([sys.executable,'-B',os.path.join(R,'scripts','figures.py'),os.path.join(R,'results.json'),os.path.join(o,'figures')],capture_output=True);need(q.returncode==0,'figures')
                for f in names[2:]:
                    with open(os.path.join(o,f),'rb') as h:need(h.read()==read(f),f'rebuild differs: {f}')
            print(f'cold rebuild with {n} thread(s): {len(names)} of {len(names)} outputs byte exact',flush=True)
def main():
    if '--write-manifest' in sys.argv:
        with open(os.path.join(R,'manifest.sha256'),'w',newline='\n') as f:f.write(''.join(f'{sha(p)}  {p}\n' for p in files()))
        print('manifest written');return 0
    try:
        F=layer_files();print('files ok',flush=True);layer_code(F);print('code ok',flush=True);layer_inputs('--no-pins' not in sys.argv);print('inputs ok',flush=True);layer_claims();print('claims ok',flush=True);layer_replay('--quick' in sys.argv)
    except Bad as e:print('FAIL',' '.join(str(e).split()));return 1
    except Exception as e:print('FAIL',type(e).__name__,' '.join(str(e).split())[:200]);return 1
    print('PASS',len(F),'files');return 0
if __name__=='__main__':sys.exit(main())
