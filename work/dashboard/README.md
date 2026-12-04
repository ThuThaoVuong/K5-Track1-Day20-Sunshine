# dashboard/

- `dashboard.png`: ảnh toàn bộ dashboard (A 6 thẻ KPI, B ba tính năng, C ba nhóm người dùng).
- Nguồn: các script Python dưới đây. Mọi `.csv` ở đây chỉ chứa bảng đã tổng hợp, không có data gốc hay chữ người học.

Chạy từ gốc repo, theo thứ tự:

| Script | Đầu ra | Phần |
|---|---|---|
| `kpi_weekly.py` | `partA_kpi.csv` | A: số theo tuần 17–22, 23–29 và cả khung 17–30/11 |
| `kpi_compare.py` | `partA_compare.csv` | A: retention kỳ trước, activation (để đối chiếu) |
| `build_partB.py` | `partB_ai_vi_tri.png/.csv`, `partB_ai_theo_ngay_hoc.csv`, `partB_so_hieu_bai.png`, `partB_so_hieu_bai_*.csv` | B: AI hỏi ở đâu, Sổ hiểu bài |
| `build_partB_video.py` | `partB_video_bo_do.png/.csv` | B: video bỏ dở ở đâu |
| `build_partB_nhan.py` | `partB_ai_nhan.png/.csv` | B: loại tin gửi AI (nhãn A, mẫu 300 tin) |
| `build_partC.py` | `partC_nhom.png/.csv` | C: ba nhóm người dùng |
| `build_dashboard.py` | `dashboard.png` | Ghép A, B, C |

`n3_video.py` tính lại luật xem hết N3 để kiểm chéo với số của Thảo; các script khác dùng lại hàm của nó. Đặt `PYTHONIOENCODING=utf-8` nếu terminal Windows báo lỗi in tiếng Việt.
