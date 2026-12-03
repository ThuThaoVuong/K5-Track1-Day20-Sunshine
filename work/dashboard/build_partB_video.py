"""Dashboard phần B · Video: người học bỏ dở ở đâu (luật N3 của Thảo, khung 17–30/11).
Chạy từ gốc repo: python work/dashboard/build_partB_video.py
Một cặp người × video "còn xem tới mốc x%" khi điểm x% độ dài nằm trong hợp các đoạn đã phát
(đoạn trùng tính một lần; tua qua thì không tính). Mẫu số: 1.145 cặp đo được.
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from n3_video import g  # noqa: E402

OUT = Path(__file__).parent
m = g[g.measurable].copy()
xs = np.arange(0, 101)
cover = np.zeros(len(xs))
for iv, dur in zip(m.iv, m.dur):
    pts = xs / 100 * dur
    hit = np.zeros(len(xs), bool)
    for a, b in iv:
        hit |= (pts >= a) & (pts <= b + 1e-9)
    hit[-1] = hit[-1] or any(b >= dur - 1 for a, b in iv)  # giây cuối thường bị làm tròn
    cover += hit
n = len(m)
pct = cover / n * 100
pd.DataFrame({"moc_pct_do_dai": xs, "so_cap_con_xem": cover.astype(int), "pct_cap": pct.round(1)}).to_csv(
    OUT / "partB_video_bo_do.csv", index=False)
drop = np.diff(pct)
worst = np.argsort(drop)[:3]

INK, INK2, GRID, BLUE = "#191919", "#666666", "#e6e6e6", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": GRID, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.labelcolor": INK2})
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=150)
ax.plot(xs, pct, color=BLUE, linewidth=2)
ax.fill_between(xs, pct, color=BLUE, alpha=0.08)
for i in [0, 10, 50, 90, 100]:
    ax.annotate(f"{pct[i]:.0f}%", (i, pct[i]), textcoords="offset points", xytext=(6 if i == 0 else (-6 if i == 100 else 0), 8),
                ha="left" if i == 0 else ("right" if i == 100 else "center"), color=INK, fontsize=9)
ax.set_xlim(0, 100); ax.set_ylim(0, 105)
ax.set_xlabel("Mốc trong video (% độ dài)")
ax.set_ylabel("% cặp người × video còn xem tới mốc")
ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
ax.set_title("Video: người học bỏ dở ở đâu? (17–30/11)", loc="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.01, f"Mẫu số: {n} cặp người × video đo được (có đoạn phát và độ dài). Hợp các đoạn đã phát, "
         "đoạn trùng tính 1 lần,\ntua qua không tính. File 04 + 03. Lọc theo work/clean/excluded_accounts.csv.",
         color=INK2, fontsize=8)
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig(OUT / "partB_video_bo_do.png"); plt.close(fig)

print("n", n, {i: round(pct[i], 1) for i in [0, 1, 5, 10, 20, 30, 50, 70, 90, 95, 99, 100]})
print("tụt mạnh nhất (mốc, điểm %):", [(int(i), round(drop[i], 1)) for i in worst])
