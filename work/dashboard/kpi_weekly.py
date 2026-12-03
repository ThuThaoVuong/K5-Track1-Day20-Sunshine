"""Tái lập metric của Thảo (Chặng 2) và tách theo hai tuần để thẻ KPI có mốc so sánh.
Chạy từ gốc repo: python work/dashboard/kpi_weekly.py  -> work/dashboard/partA_kpi.csv
"""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from n3_video import g as pairs_all, rd, ex  # noqa: E402

W = {"tuan_17_22": ("2026-11-17", "2026-11-23"), "tuan_23_29": ("2026-11-23", "2026-11-30"),
     "ca_khung_17_30": ("2026-11-17", "2026-12-01")}
src = {
    "02": rd("02_app_sessions.csv", parse_dates=["thoi_diem_vn"]),
    "04": rd("04_video_events.csv", parse_dates=["thoi_diem_vn"]),
    "05": rd("05_tutor_chat.csv", parse_dates=["thoi_diem_vn"]),
    "06": rd("06_ai_classmate_messages.csv", parse_dates=["thoi_diem_vn"]),
    "08": rd("08_notebook_events.csv", parse_dates=["thoi_diem_vn"]),
}
C = src["05"].copy()
t = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C["bam_nut"] = t.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | t.str.startswith("vì sao mình chọn sai câu này?")
E = rd("07_notebook_entries.csv", parse_dates=["tao_luc_vn"])
V = src["04"]
vid = pd.read_csv("data/03_videos.csv", encoding="utf-8-sig").set_index("video")

from n3_video import intervals  # noqa: E402
import numpy as np  # noqa: E402


def done_pairs(a, b):
    v = V[(V.thoi_diem_vn >= a) & (V.thoi_diem_vn < b)]
    p = v[v.su_kien == "video_opened"][["ma_hv", "video"]].drop_duplicates()
    f = v[(v.su_kien == "video_segments_flushed") & v.cac_doan_da_xem.notna()]
    s = f.groupby(["ma_hv", "video"]).cac_doan_da_xem.apply(list).reset_index()
    s["cov"] = s.cac_doan_da_xem.map(lambda x: sum(e - d for d, e in intervals(x)))
    p = p.merge(s[["ma_hv", "video", "cov"]], on=["ma_hv", "video"], how="left")
    p["dur"] = p.video.map(vid.do_dai_giay)
    p["done"] = p["cov"].notna() & p.dur.notna() & (np.minimum(p["cov"] / p.dur, 1) >= 0.9)
    p["ngay_hoc"] = p.video.map(vid.ngay_hoc)
    return p


rows = []
for name, (a, b) in W.items():
    a, b = pd.Timestamp(a), pd.Timestamp(b)
    inw = {k: d[(d.thoi_diem_vn >= a) & (d.thoi_diem_vn < b)] for k, d in src.items()}
    active = set().union(*[set(d.ma_hv) for d in inw.values()])
    p = done_pairs(a, b)
    c = C[(C.thoi_diem_vn >= a) & (C.thoi_diem_vn < b)]
    selfq = c[(c.kieu == "question") & ~c.bam_nut]
    e = E[(E.tao_luc_vn >= a) & (E.tao_luc_vn < b)]
    # North Star: ma_hv x ngay_hoc có video >=90% và có tự xử lý (tự hỏi / trả lời bạn học AI / viết sổ)
    proc = pd.concat([c[((c.kieu == "question") & ~c.bam_nut) | (c.kieu == "reply")][["ma_hv", "ngay_hoc"]],
                      e[["ma_hv", "ngay_hoc"]]]).drop_duplicates()
    ns = p[p.done][["ma_hv", "ngay_hoc"]].drop_duplicates().merge(proc, on=["ma_hv", "ngay_hoc"])
    rows.append(dict(
        khung=name, nguoi_hoat_dong=len(active),
        nguoi_mo_video=p.ma_hv.nunique(), nguoi_xem_hoan_thanh=p[p.done].ma_hv.nunique(),
        nguoi_tu_hoi_ai=selfq.ma_hv.nunique(), nguoi_viet_so=e.ma_hv.nunique(),
        tin_chat=len(c), tin_bam_nut=int(c.bam_nut.sum()),
        north_star_ngay_hoc=len(ns), north_star_nguoi=ns.ma_hv.nunique(),
    ))
K = pd.DataFrame(rows).set_index("khung")
K.to_csv(Path(__file__).parent / "partA_kpi.csv")
print(K.T.to_string())
