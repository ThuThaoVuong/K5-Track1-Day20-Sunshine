"""Dashboard phần B, trợ giảng AI: phân bố nhãn A trên mẫu 300 tin (Nguyễn Ánh Dương).

Nhãn do Thịnh gắn bằng model cục bộ (work/3-labeling/labels.csv, prompt v1).
Mẫu số là 300 TIN, khoảng 16/09–30/11, đã lọc tài khoản trước khi lấy mẫu.
Áp luật 1 của codebook A bằng code: tin khớp câu mở đầu do nút tự điền (cùng luật
metric 8) luôn là bam_nut. Model v1 bỏ sót 26/64 tin như vậy (21 thành hoi_sau, 5 thành
tu_hoi). Không sửa labels.csv; cột nhan_A_model giữ nhãn gốc trong bảng xuất.
Chạy từ gốc repo:  python work/dashboard/build_partB_nhan.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "dashboard"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#a6a6a6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
})

# Thứ tự theo mức trong codebook A (0 → 4); nhóm màu theo việc dashboard cần tách
ORDER = [("coc_loc", "Không nội dung", GRAY), ("ngoai_bai", "Không để học", GRAY),
         ("bam_nut", "Bấm nút", ORANGE), ("dap_ngan", "Đáp ngắn", ORANGE),
         ("tu_hoi", "Tự hỏi", BLUE), ("hoi_sau", "Hỏi sâu", BLUE),
         ("neu_y_rieng", "Nêu ý riêng", BLUE)]
GROUP = {"coc_loc": "khong_hoc", "ngoai_bai": "khong_hoc", "bam_nut": "theo_khuon",
         "dap_ngan": "theo_khuon", "tu_hoi": "tu_xu_ly", "hoi_sau": "tu_xu_ly",
         "neu_y_rieng": "tu_xu_ly"}

L = pd.read_csv(ROOT / "work" / "3-labeling" / "labels.csv")
C = pd.read_csv(ROOT / "data" / "05_tutor_chat.csv", encoding="utf-8-sig")
t = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
nut = set(C.ma_tin[t.str.startswith("giải thích giúp mình đoạn này")
                   | t.str.contains("vì sao mình chọn sai câu này", regex=False)])
L["nhan_A_model"] = L.nhan_A
L.loc[L.ma_tin.isin(nut), "nhan_A"] = "bam_nut"
n = len(L)
model = L.nhan_A_model.value_counts()
print("Tin bấm nút theo câu mở đầu:", int(L.ma_tin.isin(nut).sum()),
      "| model gắn khác bam_nut:", int((L.ma_tin.isin(nut) & (L.nhan_A_model != "bam_nut")).sum()))
cnt = L.nhan_A.value_counts().reindex([k for k, _, _ in ORDER]).fillna(0).astype(int)
tab = pd.DataFrame({"nhan_A": cnt.index, "nhom": cnt.index.map(GROUP), "so_tin": cnt.values,
                    "so_tin_model_goc": model.reindex(cnt.index).fillna(0).astype(int).values,
                    "pct_tren_300_tin": (cnt.values / n * 100).round(1)})
tab.to_csv(OUT / "partB_ai_nhan.csv", index=False)
grp = tab.groupby("nhom").so_tin.sum()

fig, ax = plt.subplots(figsize=(10, 3.9), dpi=150)
y = range(len(ORDER))
bars = ax.barh(y, cnt.values, color=[c for _, _, c in ORDER], height=0.62)
ax.set_yticks(list(y), [f"{lab}  ({k})" for k, lab, _ in ORDER])
ax.invert_yaxis()
for b, v in zip(bars, cnt.values):
    ax.text(b.get_width() + 2, b.get_y() + b.get_height() / 2,
            f"{v} · {v / n * 100:.1f}%".replace(".", ","), va="center", color=INK, fontsize=9)
ax.set_xlim(0, cnt.max() * 1.22)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
pc = lambda k: f"{grp[k] / n * 100:.1f}%".replace(".", ",")
ax.set_title("Trợ giảng AI: người học gửi loại tin gì?", loc="left", fontsize=12,
             fontweight="bold", pad=22)
ax.text(0, 1.02, f"Tự xử lý (xanh) {pc('tu_xu_ly')} · theo khuôn (cam) {pc('theo_khuon')} · "
        f"không để học (xám) {pc('khong_hoc')}", transform=ax.transAxes, color=INK2, fontsize=9)
fig.text(0.01, 0.01, "Mẫu 300 tin ngẫu nhiên / 2.049 tin đã lọc, 16/09–30/11. Nhãn A: model cục bộ (prompt v1, "
         "khớp nhãn chốt 21/30), áp lại luật 1 cho tin nút tự điền.", color=INK2, fontsize=8)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT / "partB_ai_nhan.png")
print(tab.to_string(index=False))
print(grp.to_dict())
