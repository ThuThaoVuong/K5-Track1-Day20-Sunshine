"""Dashboard phần C: ba nhóm người dùng (Nguyễn Ánh Dương).

Nhóm lấy từ work/clean/segments.csv (Thảo, Chặng 4). Khung 17–30/11, 317 người.
So sánh bằng các chỉ số KHÔNG nằm trong định nghĩa nhóm (định nghĩa dùng số ngày,
tin tự viết, trả lời bạn học AI, ý sổ), để tránh vòng lặp "nhóm chủ động thì chủ động".
Chạy từ gốc repo (cần kpi_weekly.py chạy được):  python work/dashboard/build_partC.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "dashboard"
sys.path.insert(0, str(OUT))
import kpi_weekly as k  # noqa: E402  (tái dùng luật N3, bam_nut, ngày học)

INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#a6a6a6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
})
SEG = ["Ghé qua", "Học đều", "Học chủ động"]

S = pd.read_csv(ROOT / "work" / "clean" / "segments.csv", encoding="utf-8-sig")
a, b = pd.Timestamp("2026-11-17"), pd.Timestamp("2026-12-01")
C = k.C[(k.C.thoi_diem_vn >= a) & (k.C.thoi_diem_vn < b)]
btn = C[C.bam_nut].groupby("ma_hv").size()
S["tin_bam_nut"] = S.ma_hv.map(btn).fillna(0).astype(int)

# Nhãn A (mẫu 300 tin, Thịnh) nối về người qua file 05. Chỉ tin của người có trong segments.
L = pd.read_csv(ROOT / "work" / "3-labeling" / "labels.csv")
L.loc[L.ma_tin.isin(set(k.C.ma_tin[k.C.bam_nut])), "nhan_A"] = "bam_nut"  # luật 1, như build_partB_nhan.py
L = L.merge(k.src["05"][["ma_tin", "ma_hv"]], on="ma_tin").merge(S[["ma_hv", "segment"]], on="ma_hv")
GROUP = {"coc_loc": "Không để học", "ngoai_bai": "Không để học", "bam_nut": "Theo khuôn",
         "dap_ngan": "Theo khuôn", "tu_hoi": "Tự xử lý", "hoi_sau": "Tự xử lý",
         "neu_y_rieng": "Tự xử lý"}
L["nhom_nhan"] = L.nhan_A.map(GROUP)
lab = pd.crosstab(L.segment, L.nhom_nhan).reindex(SEG)[["Tự xử lý", "Theo khuôn", "Không để học"]]

g = S.groupby("segment")
T = pd.DataFrame({
    "so_nguoi": g.size(),
    "pct_nguoi_hoat_dong": g.size() / len(S) * 100,
    "pct_xem_het_1_video": g.so_video_xem_het_n3.apply(lambda s: (s > 0).mean() * 100),
    "tb_video_xem_het": g.so_video_xem_het_n3.mean(),
    "pct_co_tin_bam_nut": g.tin_bam_nut.apply(lambda s: (s > 0).mean() * 100),
    "nguoi_co_tin_trong_mau_nhan": L.groupby("segment").ma_hv.nunique(),
    "tin_trong_mau_nhan": lab.sum(axis=1),
    "pct_tin_tu_xu_ly": lab["Tự xử lý"] / lab.sum(axis=1) * 100,
    "pct_tin_theo_khuon": lab["Theo khuôn"] / lab.sum(axis=1) * 100,
}).reindex(SEG).round(1)
T.index.name = "segment"
T.to_csv(OUT / "partC_nhom.csv")

fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10, 3.6), dpi=150,
                                 gridspec_kw={"width_ratios": [1, 1, 1.25]})
colors = [GRAY, BLUE, AQUA]
yy = range(len(SEG))
fmt = lambda v: f"{v:.1f}%".replace(".", ",")

bars = a1.barh(yy, T.so_nguoi, color=colors, height=0.6)
for bb, n_, p in zip(bars, T.so_nguoi, T.pct_nguoi_hoat_dong):
    a1.text(bb.get_width() + 3, bb.get_y() + bb.get_height() / 2, f"{int(n_)} · {fmt(p)}",
            va="center", fontsize=9)
a1.set_yticks(list(yy), SEG)
a1.set_xlim(0, T.so_nguoi.max() * 1.55)
a1.set_title("Số người (/317)", loc="left", fontsize=10.5, fontweight="bold")

bars = a2.barh(yy, T.pct_xem_het_1_video, color=colors, height=0.6)
for bb, v in zip(bars, T.pct_xem_het_1_video):
    a2.text(bb.get_width() + 2, bb.get_y() + bb.get_height() / 2, fmt(v), va="center", fontsize=9)
a2.set_yticks(list(yy), [""] * 3)
a2.set_xlim(0, 100)
a2.set_title("Xem hết ≥1 video (N3)", loc="left", fontsize=10.5, fontweight="bold")

left = pd.Series(0.0, index=SEG)
share = lab.div(lab.sum(axis=1), axis=0) * 100
for col, c in zip(share.columns, [BLUE, ORANGE, GRAY]):
    a3.barh(list(yy), share[col], left=left, color=c, height=0.6, label=col,
            edgecolor="white", linewidth=1.5)
    for i, s_ in enumerate(SEG):
        if share.loc[s_, col] >= 12:
            a3.text(left[s_] + share.loc[s_, col] / 2, i, f"{share.loc[s_, col]:.0f}%",
                    ha="center", va="center", color="white", fontsize=8.5)
    left += share[col]
a3.set_yticks(list(yy), [f"n={int(v)} tin" for v in lab.sum(axis=1)])
a3.set_xlim(0, 100)
a3.legend(frameon=False, ncol=3, fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.04))
a3.set_title("Loại tin gửi AI (nhãn A)", loc="left", fontsize=10.5, fontweight="bold")
for ax in (a1, a2, a3):
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
fig.text(0.01, 0.01, "Nhóm: work/clean/segments.csv, 17–30/11, 317 người. Video: người có ≥1 video ≥90% (không nằm trong định nghĩa nhóm). "
         "Nhãn: tin của các nhóm trong mẫu 300 tin (16/09–30/11).", color=INK2, fontsize=7)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(OUT / "partC_nhom.png")
print(T.to_string())
print(lab)
