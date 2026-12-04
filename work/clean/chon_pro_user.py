"""Chọn 4 pro user từ nhóm Học chủ động (Chặng 4, Bước 2).

Chạy từ gốc repo:  python work/clean/chon_pro_user.py
Đầu vào: work/clean/segments.csv (Thảo), data/04, data/05. Khung 17–30/11, đã lọc N1.
Đầu ra: work/clean/pro_users.csv (chỉ mã và số đếm, không có chữ người học).

Luật chọn:
1. Thuộc nhóm "Học chủ động" (29 người).
2. Chủ động thật: đạt ít nhất 2 trong 3 tiêu chí của nhóm
   (tin tự viết >= 5, trả lời bạn học AI >= 1, ý sổ >= 2).
3. Không "nhiều" vì thao tác có sẵn (câu hỏi trước chọn pro user ở docs/4):
   - tin bấm nút ít hơn tin tự viết;
   - phần video phát lúc tab ẩn (ly_do_ghi = hidden) <= 30% thời lượng đã phát
     (trung bình mọi người: 14%).
4. Xếp theo số ngày hoạt động (đều đặn), rồi số tiêu chí đạt, rồi số video xem hết; lấy 4.
Pro user 1, 2: Dương đọc. Pro user 3, 4: Thịnh đọc (TEAM.md).
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
A, B = pd.Timestamp("2026-11-17"), pd.Timestamp("2026-12-01")
NUT = ("giải thích giúp mình đoạn này trong bài giảng:", "vì sao mình chọn sai câu này?")


def phut_da_phat(doan):
    """Tổng giây trong một chuỗi đoạn 'a-b;c-d' (một lần gửi)."""
    tong = 0.0
    for p in str(doan).split(";"):
        if "-" in p:
            try:
                a, b = (float(x) for x in p.split("-", 1))
            except ValueError:
                continue
            tong += max(b - a, 0)
    return tong


S = pd.read_csv(ROOT / "work/clean/segments.csv", encoding="utf-8-sig")
P = S[S.segment == "Học chủ động"].copy()

C = pd.read_csv(ROOT / "data/05_tutor_chat.csv", encoding="utf-8-sig", parse_dates=["thoi_diem_vn"])
C = C[(C.thoi_diem_vn >= A) & (C.thoi_diem_vn < B)]
t = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C = C[t.str.startswith(NUT[0]) | t.str.startswith(NUT[1])]
P["tin_bam_nut"] = P.ma_hv.map(C.groupby("ma_hv").size()).fillna(0).astype(int)

V = pd.read_csv(ROOT / "data/04_video_events.csv", encoding="utf-8-sig", parse_dates=["thoi_diem_vn"])
V = V[(V.thoi_diem_vn >= A) & (V.thoi_diem_vn < B) & (V.su_kien == "video_segments_flushed")
      & V.cac_doan_da_xem.notna()].copy()
V["giay"] = V.cac_doan_da_xem.map(phut_da_phat)
tong = V.groupby("ma_hv").giay.sum()
an = V[V.ly_do_ghi == "hidden"].groupby("ma_hv").giay.sum()
P["pct_phat_luc_tab_an"] = (P.ma_hv.map(an / tong).fillna(0) * 100).round(1)

tu_viet = P.so_tin_tu_viet_khong_tinh_nut_tu_dien
P["so_tieu_chi_dat"] = ((tu_viet >= 5).astype(int) + (P.so_lan_tra_loi_ban_hoc_ai >= 1)
                        + (P.so_y_viet_trong_so >= 2))
P["qua_luat"] = ((P.so_tieu_chi_dat >= 2) & (P.tin_bam_nut < tu_viet)
                 & (P.pct_phat_luc_tab_an <= 30))
P["ly_do_loai"] = ""
P.loc[P.so_tieu_chi_dat < 2, "ly_do_loai"] = "chỉ đạt 1 tiêu chí"
P.loc[(P.so_tieu_chi_dat >= 2) & (P.tin_bam_nut >= tu_viet), "ly_do_loai"] = "bấm nút nhiều hơn tự viết"
P.loc[(P.so_tieu_chi_dat >= 2) & (P.pct_phat_luc_tab_an > 30), "ly_do_loai"] = "phát video lúc tab ẩn > 30%"

chon = (P[P.qua_luat]
        .sort_values(["so_ngay_hoat_dong", "so_tieu_chi_dat", "so_video_xem_het_n3"], ascending=False)
        .head(4).copy())
chon.insert(0, "pro_user", range(1, len(chon) + 1))
chon["nguoi_doc"] = ["Nguyễn Ánh Dương", "Nguyễn Ánh Dương", "Đinh Lê Thịnh", "Đinh Lê Thịnh"][:len(chon)]
cols = ["pro_user", "ma_hv", "nhom_lop", "so_ngay_hoat_dong", "so_video_xem_het_n3",
        "so_tin_tu_viet_khong_tinh_nut_tu_dien", "tin_bam_nut", "so_lan_tra_loi_ban_hoc_ai",
        "so_y_viet_trong_so", "so_tieu_chi_dat", "pct_phat_luc_tab_an", "nguoi_doc"]
chon[cols].to_csv(ROOT / "work/clean/pro_users.csv", index=False, encoding="utf-8-sig")
print(chon[cols].to_string(index=False))
print("\nĐạt >= 2 tiêu chí nhưng bị loại:")
print(P[(P.so_tieu_chi_dat >= 2) & ~P.qua_luat][["ma_hv", "ly_do_loai"]].to_string(index=False))
print("Tin cả kỳ (file 05) của 4 người:",
      pd.read_csv(ROOT / "data/05_tutor_chat.csv", encoding="utf-8-sig")
      .query("ma_hv in @chon.ma_hv").groupby("ma_hv").size().to_dict())
