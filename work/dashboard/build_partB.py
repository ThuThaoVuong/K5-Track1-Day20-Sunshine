"""Dashboard phần B: Trợ giảng AI và Sổ hiểu bài (Nguyễn Ánh Dương).

Chạy từ gốc repo:  python work/dashboard/build_partB.py
Đầu ra (chỉ số tổng hợp, không chép chữ người học) nằm trong work/dashboard/.
Danh sách lọc: work/clean/excluded_accounts.csv nếu đã có (Thảo chốt ở N1),
nếu chưa thì lọc tạm hai nhóm dev và labcoach-k3.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "dashboard"

INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
})


def read(name, **kw):
    return pd.read_csv(DATA / name, encoding="utf-8-sig", **kw)


def excluded_ids():
    f = ROOT / "work" / "clean" / "excluded_accounts.csv"
    if f.exists():
        return set(pd.read_csv(f, encoding="utf-8-sig").ma_hv), "work/clean/excluded_accounts.csv"
    L = read("01_learners.csv")
    return set(L[L.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv), "lọc tạm dev + labcoach-k3"


EXCL, EXCL_NOTE = excluded_ids()

# ---------- Trợ giảng AI: hỏi ở đâu trong bài ----------
C = read("05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
C = C[~C.ma_hv.isin(EXCL)].copy()
text = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C["bam_nut"] = text.str.startswith("giải thích giúp mình đoạn này") | text.str.contains(
    "vì sao mình chọn sai câu này", regex=False)
C["loai"] = C.bam_nut.map({True: "Bấm nút (tự điền)", False: "Tự gõ"})

by_day = (C.groupby("ngay_hoc")
          .agg(so_tin=("ma_tin", "size"),
               tin_tu_go=("bam_nut", lambda s: int((~s).sum())),
               tin_bam_nut=("bam_nut", "sum"),
               so_nguoi=("ma_hv", "nunique"))
          .reset_index())
by_day.to_csv(OUT / "partB_ai_theo_ngay_hoc.csv", index=False)

pos = C[C.kenh.eq("video_question") & C.vi_tri_trong_video_giay.notna()].copy()
pos["phut"] = pos.vi_tri_trong_video_giay / 60
pos["bin_30s"] = (pos.vi_tri_trong_video_giay // 30 * 30).astype(int)
(pos.groupby(["ngay_hoc", "bin_30s", "loai"]).size().rename("so_tin").reset_index()
    .to_csv(OUT / "partB_ai_vi_tri.csv", index=False))

days = sorted(pos.ngay_hoc.unique())
ypos = {d: i for i, d in enumerate(days)}
fig, ax = plt.subplots(figsize=(10, 5.2), dpi=150)
for loai, color, off in [("Tự gõ", BLUE, -0.15), ("Bấm nút (tự điền)", ORANGE, 0.15)]:
    s = pos[pos.loai == loai]
    ax.scatter(s.phut, s.ngay_hoc.map(ypos) + off, s=14, color=color, alpha=0.45,
               linewidths=0, label=f"{loai} ({len(s)} tin)")
ax.set_yticks(range(len(days)), [f"Ngày {d}" for d in days])
ax.invert_yaxis()
ax.set_xlabel("Vị trí trong video khi gửi tin (phút)")
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right")
ax.set_title("Trợ giảng AI: người học hỏi ở đoạn nào của bài? (16/09–30/11)", loc="left",
             fontsize=12, fontweight="bold")
fig.text(0.01, 0.01, f"Mỗi chấm là 1 tin hỏi trong khung dưới video (kenh = video_question, có vị trí). "
         f"File 05, toàn kỳ 16/09–30/11. {EXCL_NOTE}.", color=INK2, fontsize=8)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(OUT / "partB_ai_vi_tri.png")
plt.close(fig)

# ---------- Sổ hiểu bài: từ ngày ra mắt 17/11 ----------
N = read("08_notebook_events.csv", parse_dates=["thoi_diem_vn"])
N = N[~N.ma_hv.isin(EXCL)].copy()
N["ngay"] = N.thoi_diem_vn.dt.date
rev = N[N.su_kien == "so_hieu_bai_reviewed"]
daily = pd.DataFrame({
    "nguoi_mo_so": N[N.su_kien == "so_hieu_bai_opened"].groupby("ngay").ma_hv.nunique(),
    "nguoi_viet_duoc_nhan_xet": rev.groupby("ngay").ma_hv.nunique(),
    "nguoi_viet_lai_sau_nhan_xet": rev[rev.lan_nho_nhan_xet >= 2].groupby("ngay").ma_hv.nunique(),
}).reindex(pd.date_range("2026-11-17", "2026-11-30").date).fillna(0).astype(int)
daily.index.name = "ngay"
daily.to_csv(OUT / "partB_so_hieu_bai_theo_ngay.csv")

# Phễu dùng file 07 để khớp N4 (Thảo): 2 người có bản viết trong 07
# nhưng file 08 không ghi so_hieu_bai_reviewed, nên đếm theo 08 sẽ thiếu.
E = read("07_notebook_entries.csv")
E = E[~E.ma_hv.isin(EXCL)]
funnel = {
    "Mở sổ": N[N.su_kien == "so_hieu_bai_opened"].ma_hv.nunique(),
    "Viết, được nhận xét": E[E.so_lan_nho_nhan_xet >= 1].ma_hv.nunique(),
    "Nhờ nhận xét ≥ 2 lần": E[E.so_lan_nho_nhan_xet >= 2].ma_hv.nunique(),
}
print("Người có bản viết ở 07 nhưng không có reviewed ở 08:", len(set(E.ma_hv) - set(rev.ma_hv)))
pd.Series(funnel, name="so_nguoi").to_csv(OUT / "partB_so_hieu_bai_pheu.csv")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4), dpi=150, gridspec_kw={"width_ratios": [2.2, 1]})
x = pd.to_datetime(daily.index)
for col, color, name in [("nguoi_mo_so", BLUE, "Mở sổ"),
                         ("nguoi_viet_duoc_nhan_xet", ORANGE, "Viết, được nhận xét"),
                         ("nguoi_viet_lai_sau_nhan_xet", AQUA, "Viết lại sau nhận xét")]:
    a1.plot(x, daily[col], color=color, linewidth=2, marker="o", markersize=4, label=name)
a1.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d/%m"))
a1.set_ylabel("Số người trong ngày")
a1.grid(axis="y", color=GRID, linewidth=0.8)
a1.legend(frameon=False)
a1.set_title("Sổ hiểu bài theo ngày, từ 17/11", loc="left", fontsize=12, fontweight="bold")
names, vals = list(funnel), list(funnel.values())
bars = a2.barh(names, vals, color=[BLUE, ORANGE, AQUA], height=0.55)
a2.invert_yaxis()
for b, v in zip(bars, vals):
    a2.text(b.get_width() + max(vals) * 0.02, b.get_y() + b.get_height() / 2, str(v),
            va="center", color=INK)
a2.set_xlim(0, max(vals) * 1.2)
a2.set_xticks([])
a2.spines["bottom"].set_visible(False)
a2.set_title("Cả giai đoạn (số người)", loc="left", fontsize=11)
fig.text(0.01, 0.01, f"Theo ngày: file 08 (opened, reviewed; lan_nho_nhan_xet ≥ 2 = viết lại). Phễu: mở sổ từ 08, viết và nhờ nhận xét từ 07. "
         f"{EXCL_NOTE}.", color=INK2, fontsize=8)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT / "partB_so_hieu_bai.png")
plt.close(fig)

# ---------- Tóm tắt để ghi vào 2-metrics-dashboard.md ----------
print("Lọc:", EXCL_NOTE, "| số tài khoản bỏ:", len(EXCL))
print("AI: tổng tin", len(C), "| bấm nút", int(C.bam_nut.sum()), f"({C.bam_nut.mean():.1%})",
      "| người gửi tin", C.ma_hv.nunique(), "| người có ≥1 tin tự gõ", C[~C.bam_nut].ma_hv.nunique())
print("AI có vị trí:", len(pos), "| trung vị phút", round(pos.phut.median(), 1))
print("AI theo ngày học:\n", by_day.to_string(index=False))
q = pos.groupby("ngay_hoc").bin_30s.agg(lambda s: s.value_counts().index[0])
print("Đoạn 30s nhiều tin nhất mỗi ngày học (giây):", q.to_dict())
print("Sổ phễu:", funnel)
print("Sổ theo ngày:\n", daily.to_string())
