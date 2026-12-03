import pandas as pd, numpy as np
D='data/'
ex=set(pd.read_csv('work/clean/excluded_accounts.csv',encoding='utf-8-sig').ma_hv)
rd=lambda f,**k: (lambda d:d[~d.ma_hv.isin(ex)])(pd.read_csv(D+f,encoding='utf-8-sig',**k))
W0,W1=pd.Timestamp('2026-11-17'),pd.Timestamp('2026-12-01')
V=rd('04_video_events.csv',parse_dates=['thoi_diem_vn']); V=V[(V.thoi_diem_vn>=W0)&(V.thoi_diem_vn<W1)]
vid=pd.read_csv(D+'03_videos.csv',encoding='utf-8-sig').set_index('video').do_dai_giay
pairs=V[V.su_kien=='video_opened'][['ma_hv','video']].drop_duplicates()
def intervals(segs):
    iv=[]
    for s in segs:
        for p in str(s).split(';'):
            if '-' in p:
                a,b=p.split('-',1)
                try: a,b=float(a),float(b)
                except: continue
                if b>a: iv.append((a,b))
    iv.sort(); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
f=V[(V.su_kien=='video_segments_flushed')&V.cac_doan_da_xem.notna()]
g=f.groupby(['ma_hv','video']).cac_doan_da_xem.apply(list).reset_index()
g['iv']=g.cac_doan_da_xem.map(intervals)
g['covered']=g.iv.map(lambda x:sum(b-a for a,b in x))
g=pairs.merge(g[['ma_hv','video','iv','covered']],on=['ma_hv','video'],how='left')
g['dur']=g.video.map(vid)
g['measurable']=g.dur.notna()&g.covered.notna()
g['pct']=np.minimum(g.covered/g.dur,1)
g['done']=g.measurable&(g.pct>=0.9)
