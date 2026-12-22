"""Fills REPORT.template.md with numbers from results.json."""
import json,os,re,sys
R0=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def get(o,p):
    for k in p.split('/'):o=o[int(k)] if isinstance(o,list) else o[k]
    return o
def render(R):
    with open(os.path.join(R0,'scripts','REPORT.template.md'),encoding='utf8') as f:t=f.read()
    A=R['astrometry_2025'];M=A['medians_10_moons_without_perdita'];H=R['holdout'];rows=[]
    for w,V in H.items():
        if V['n_in_median']<2:continue
        n=sorted(V['images_per_measured_moon'].values());rows.append((V['date'],f"{V['n_measured']} / {V['n_in_median']}",str(n[0]) if n[0]==n[-1] else f'{n[0]} to {n[-1]}',*[V['models'][K]['median_mas_without_perdita'] for K in('ura115','ura184','frozen')]))
    for w,d in(('2025-02','2025-02-02'),('2025-10','2025-10-07')):rows.append((d,'11 / 10','per integration',M[w]['ura115_mas'],M[w]['ura184_mas'],M[w]['fit_mas']))
    T={'TABLE_VISITS':'\n'.join(f"| {a} | {b} | {c} | {x:.0f} | {y:.0f} | {z:.0f}{' (fitted)' if c.startswith('per') else ''} |" for a,b,c,x,y,z in sorted(rows))}
    ms=sorted((m for m in A if isinstance(A[m],dict) and 'published_n' in A[m]),key=lambda m:-A[m]['2025-10']['ura184_mas']);T['LIST_MOONS']='; '.join(f"{m} {A[m]['2025-10']['ura184_mas']:.0f} against {A[m]['2025-10']['ura115_mas']:.0f}" for m in ms)
    lab=[('fitted_median','median of the moons (as submitted)'),('leave_one_out','median of the other moons only'),('mean_offset','mean of the moons'),('frozen_fit_offset','my frozen orbits, blind to both kernels'),('no_offset','nothing (telescope pointing as delivered)')]
    T['TABLE_OFFSETS']='\n'.join('| '+l+' | '+' | '.join(f"{H[w]['offset_sensitivity'][K][k]:.0f}" for w in('08975005001','08975006001') for K in('ura184','ura115'))+' |' for k,l in lab)
    T['TABLE_PERIODS']='\n'.join(f"| {p['period_days']:.0f} | {p['chi2']:.1f} | {p['amplitude_deg']:.1f} |" for p in R['perdita_libration']['jwst']['chosen_periods'])
    T['TABLE_ALIASES']='\n'.join(f"| {a['revolutions']} | {a['period_days']} | {a['sigma_from_radius']:+.1f} | {'yes' if a['central_nine'] else ''} |" for a in R['s2025u1']['aliases'])
    def one(m):
        s=m.group(1)
        if s in T:return T[s]
        k=1.;f=None
        for q,v in(('MAS:',1e3),('MM:',1.),('ABS:',1.)):
            if s.startswith(q):s=s[len(q):];k=v;f=q
        p,_,fmt=s.partition(':');v=get(R,p)
        if f=='MM:':return '0.001' if v*1e3<.001 else f'{v*1e3:.3f}'
        if f=='ABS:':v=abs(v)
        return format(v*k if k!=1 else v,fmt)
    o=re.sub(r'\{\{(.+?)\}\}',one,t)
    if '{{' in o:raise ValueError('unfilled field')
    return o
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf8') as f:R=json.load(f)
    with open(sys.argv[2],'w',encoding='utf8',newline='\n') as f:f.write(render(R))
