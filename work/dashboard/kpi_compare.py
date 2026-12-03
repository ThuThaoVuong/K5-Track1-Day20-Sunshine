"""Mốc so sánh cho thẻ retention và activation (theo luật của Thảo, Chặng 2).
Chạy từ gốc repo: python work/dashboard/kpi_compare.py -> work/dashboard/partA_compare.csv
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from n3_video import rd, intervals  # noqa: E402

files = {k: rd(f, parse_dates=["thoi_diem_vn"]) for k, f in {
    "02": "02_app_sessions.csv", "04": "04_video_events.csv", "05": "05_tutor_chat.csv",
    "06": "06_ai_classmate_messages.csv", "08": "08_notebook_events.csv"}.items()}
allev = pd.concat([d[["ma_hv", "thoi_diem_vn"]] for d in files.values()])


def users(a, b):
    a, b = pd.Timestamp(a), pd.Timestamp(b)
    return set(allev[(allev.thoi_diem_vn >= a) & (allev.thoi_diem_vn < b)].ma_hv)


out = []
for lab, w1, w2 in [("10-16/11 -> 17-22/11", ("2026-11-10", "2026-11-17"), ("2026-11-17", "2026-11-23")),
                    ("17-22/11 -> 23-29/11", ("2026-11-17", "2026-11-23"), ("2026-11-23", "2026-11-30"))]:
    u1, u2 = users(*w1), users(*w2)
    out.append(dict(chi_so="retention_tuan_ke_tiep", ky=lab, tu_so=len(u1 & u2), mau_so=len(u1)))

# Activation 7 ngày: phiên session_started đầu tiên từ 06/10; có cặp người x video >= 90% trong 7 ngày
S = files["02"]
first = S[(S.su_kien == "session_started") & (S.thoi_diem_vn >= "2026-10-06")].groupby("ma_hv").thoi_diem_vn.min()
V = files["04"]
vid = pd.read_csv("data/03_videos.csv", encoding="utf-8-sig").set_index("video").do_dai_giay
V = V[V.ma_hv.isin(first.index)].copy()
V["start"] = V.ma_hv.map(first)
V = V[(V.thoi_diem_vn >= V.start) & (V.thoi_diem_vn < V.start + pd.Timedelta(days=7))]
f = V[(V.su_kien == "video_segments_flushed") & V.cac_doan_da_xem.notna()]
s = f.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(list).reset_index()
s["cov"] = s.cac_doan_da_xem.map(lambda x: sum(e - d for d, e in intervals(x)))
s["dur"] = s.video.map(vid)
act = set(s[s.dur.notna() & (np.minimum(s["cov"] / s.dur, 1) >= 0.9)].ma_hv)
coh = pd.DataFrame({"first": first})
coh["dot"] = np.where(coh["first"] < "2026-11-05", "vào lần đầu 06/10-04/11", "vào lần đầu từ 05/11")
coh["act"] = coh.index.isin(act)
out.append(dict(chi_so="activation_7_ngay", ky="tất cả", tu_so=int(coh.act.sum()), mau_so=len(coh)))
for d, gr in coh.groupby("dot"):
    out.append(dict(chi_so="activation_7_ngay", ky=d, tu_so=int(gr.act.sum()), mau_so=len(gr)))
R = pd.DataFrame(out)
R["ty_le"] = (R.tu_so / R.mau_so * 100).round(1)
R.to_csv(Path(__file__).parent / "partA_compare.csv", index=False)
print(R.to_string(index=False))
