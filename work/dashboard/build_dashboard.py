"""Ghép dashboard.png: phần A (6 thẻ KPI) + phần B (ba tính năng) + phần C (ba nhóm).
Chạy từ gốc repo, sau các script partB và kpi:
  python work/dashboard/kpi_weekly.py
  python work/dashboard/kpi_compare.py
  python work/dashboard/build_partB.py
  python work/dashboard/build_partB_video.py
  python work/dashboard/build_partB_nhan.py
  python work/dashboard/build_partC.py
  python work/dashboard/build_dashboard.py
"""
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).parent
K = pd.read_csv(OUT / "partA_kpi.csv", index_col=0)
R = pd.read_csv(OUT / "partA_compare.csv")
w1, w2, al = K.loc["tuan_17_22"], K.loc["tuan_23_29"], K.loc["ca_khung_17_30"]
ret = R[R.chi_so == "retention_tuan_ke_tiep"].reset_index(drop=True)


def pc(a, b):
    return f"{a / b * 100:.1f}%".replace(".", ",")


CARDS = [
    ("North Star · ngày học hoàn tất", f"{al.north_star_ngay_hoc}",
     f"ma_hv × ngày học có ≥1 video ≥90% và tự hỏi / trả lời AI / viết sổ ({al.north_star_nguoi} người)",
     "Đếm, không có mẫu số",
     f"Tuần 17–22: {w1.north_star_ngay_hoc} → tuần 23–29: {w2.north_star_ngay_hoc}", "Outcome proxy"),
    ("Xem hoàn thành video", pc(al.nguoi_xem_hoan_thanh, al.nguoi_mo_video),
     "Người có ≥1 video phát ≥90% độ dài (gộp đoạn trùng)",
     f"{al.nguoi_xem_hoan_thanh}/{al.nguoi_mo_video} người mở video",
     f"{pc(w1.nguoi_xem_hoan_thanh, w1.nguoi_mo_video)} → {pc(w2.nguoi_xem_hoan_thanh, w2.nguoi_mo_video)}",
     "Outcome proxy"),
    ("Quay lại tuần kế tiếp", pc(ret.tu_so[1], ret.mau_so[1]),
     "Hoạt động tuần 17–22/11 và có ≥1 ngày hoạt động tuần 23–29/11",
     f"{ret.tu_so[1]}/{ret.mau_so[1]} người hoạt động tuần 17–22",
     f"Kỳ trước (10–16 → 17–22): {pc(ret.tu_so[0], ret.mau_so[0])}", "Outcome hành vi"),
    ("Tự hỏi trợ giảng Snoop", pc(al.nguoi_tu_hoi_ai, al.nguoi_hoat_dong),
     "Người có ≥1 câu hỏi tự gõ (không tính tin bấm nút)",
     f"{al.nguoi_tu_hoi_ai}/{al.nguoi_hoat_dong} người hoạt động",
     f"{pc(w1.nguoi_tu_hoi_ai, w1.nguoi_hoat_dong)} → {pc(w2.nguoi_tu_hoi_ai, w2.nguoi_hoat_dong)}", "Output"),
    ("Viết Sổ hiểu bài", pc(al.nguoi_viet_so, al.nguoi_hoat_dong),
     "Người viết ≥1 ý trong sổ (file 07)",
     f"{al.nguoi_viet_so}/{al.nguoi_hoat_dong} người hoạt động từ 17/11",
     f"{pc(w1.nguoi_viet_so, w1.nguoi_hoat_dong)} → {pc(w2.nguoi_viet_so, w2.nguoi_hoat_dong)}",
     "Output gần outcome"),
    ("Canh chừng · tin AI do nút tự điền", pc(al.tin_bam_nut, al.tin_chat),
     "Tin khớp 2 câu mở đầu tự điền / tổng tin chat",
     f"{al.tin_bam_nut}/{al.tin_chat} tin",
     f"{pc(w1.tin_bam_nut, w1.tin_chat)} → {pc(w2.tin_bam_nut, w2.tin_chat)}", "Guardrail"),
]

INK, INK2, LINE, PAGE = "#191919", "#666666", "#e3e3e3", "#f9f9f9"
TAG = {"Outcome proxy": "#008a17", "Outcome hành vi": "#008a17", "Output": "#666666",
       "Output gần outcome": "#666666", "Guardrail": "#f47230"}
plt.rcParams.update({"font.family": "DejaVu Sans"})

imgs = [mpimg.imread(OUT / f) for f in
        ["partB_video_bo_do.png", "partB_ai_vi_tri.png", "partB_ai_nhan.png",
         "partB_so_hieu_bai.png", "partC_nhom.png"]]
W = 10.0
ratio = [W * i.shape[0] / i.shape[1] for i in imgs]
heights = [0.9, 4.6, 0.5] + ratio[:4] + [0.5, ratio[4]]
fig = plt.figure(figsize=(W, sum(heights)), dpi=150, facecolor=PAGE)
gs = fig.add_gridspec(len(heights), 1, height_ratios=heights, hspace=0.05,
                      left=0.03, right=0.97, top=0.995, bottom=0.005)


def header(ax, title, sub):
    ax.axis("off")
    ax.text(0, 0.62, title, fontsize=15, fontweight="bold", color=INK, va="center")
    ax.text(0, 0.12, sub, fontsize=9, color=INK2, va="center")


header(fig.add_subplot(gs[0]), "Preclass · Dashboard sản phẩm",
       "A. Tổng quan — khung chung 17–30/11/2026, đã lọc 28 tài khoản (work/clean/excluded_accounts.csv). "
       "Mũi tên: tuần 17–22 → tuần 23–29.")

cards = gs[1].subgridspec(2, 3, wspace=0.06, hspace=0.12)
for k, (title, value, defin, denom, comp, tag) in enumerate(CARDS):
    ax = fig.add_subplot(cards[k // 3, k % 3])
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(LINE)
    ax.set_facecolor("white")
    ax.text(0.05, 0.9, title, fontsize=9, fontweight="bold", color=INK, va="top")
    ax.text(0.05, 0.66, value, fontsize=24, fontweight="bold", color=INK, va="center")
    ax.text(0.05, 0.47, denom, fontsize=8, color=INK, va="center")
    ax.text(0.05, 0.32, textwrap.fill(defin, 52), fontsize=7.2, color=INK2, va="center")
    ax.text(0.05, 0.12, comp, fontsize=8, color=INK, va="center")
    ax.text(0.95, 0.66, tag, fontsize=7.5, color="white", va="center", ha="right",
            bbox=dict(boxstyle="round,pad=0.25", fc=TAG[tag], ec="none"))

header(fig.add_subplot(gs[2]), "B. Theo tính năng", "Video · Trợ giảng AI (vị trí, loại tin) · Sổ hiểu bài")
header(fig.add_subplot(gs[7]), "C. Phân nhóm người dùng",
       "Ghé qua: 1 ngày · Học đều: ≥2 ngày, ít tự xử lý · Học chủ động: ≥2 ngày và tự viết ≥5 tin / trả lời bạn học AI / ≥2 ý sổ")
for k, im in enumerate(imgs):
    ax = fig.add_subplot(gs[3 + k if k < 4 else 8])
    ax.imshow(im)
    ax.axis("off")
fig.savefig(OUT / "dashboard.png", facecolor=PAGE)
print("saved", OUT / "dashboard.png")
for c in CARDS:
    print(" | ".join(c))
