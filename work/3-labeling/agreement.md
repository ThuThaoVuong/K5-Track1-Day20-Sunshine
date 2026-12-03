# Độ khớp (Chặng 3)

Đã lưu 30 dự đoán mù trong [`blind-v1.csv`](blind-v1.csv), theo thứ tự gốc trên phiếu. Model chạy là Qwen3-4B-Instruct-2507 Q4_K_M qua node-llama-cpp trên CPU. Chưa tính độ khớp chính thức vì bản nộp nhãn tay mới có nhãn của người thứ nhất, còn thiếu nhãn người thứ hai và nhãn chốt.

Lưu dự đoán nhãn A của v1 cho đủ 30 tin trước khi mở `nhan_nguoi_1`, `nhan_nguoi_2` hoặc `nhan_chot`. Chỉ đưa các trường `ma_tin`, `kieu`, `cau_hoc_vien_viet`, `loi_ai_dang_duoc_tra_loi` và `tin_truoc_cua_nguoi_hoc_trong_hoi_thoai` từ phiếu vào đầu vào. Dùng thứ tự `stt` trên phiếu để lấy 15 tin đầu phân tích lỗi và sửa prompt. Dùng 15 tin sau để so sánh v1 với v2 trên cùng các mã tin.

| So sánh nhãn A | Phạm vi | Số khớp | % |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 30 tin | | |
| Model (prompt v1) với nhãn chốt | 30 tin | | |
| Model (prompt v1) với nhãn chốt | 15 tin sau | | |
| Model (prompt v2) với nhãn chốt | Cùng 15 tin sau | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên mẫu 300 tin

Mẫu ngẫu nhiên không hoàn lại từ 2.049 tin sau lọc, hạt giống `20261204`. Các tin trong mẫu trải từ 16/09 đến 30/11/2026. Kết quả lấy từ [`labels.csv`](labels.csv), dùng Qwen3-4B-Instruct-2507 Q4_K_M cục bộ, prompt v1 và bộ nhãn B đã chốt sau lượt thử 50 tin.

| Bộ nhãn | Nhãn | Số tin | % trên mẫu 300 tin đã lọc |
|---|---|---|---|
| A | `coc_loc` | 29 | 9,7% |
| A | `ngoai_bai` | 23 | 7,7% |
| A | `bam_nut` | 43 | 14,3% |
| A | `dap_ngan` | 11 | 3,7% |
| A | `tu_hoi` | 112 | 37,3% |
| A | `hoi_sau` | 52 | 17,3% |
| A | `neu_y_rieng` | 30 | 10,0% |
| B | `hieu_khai_niem` | 129 | 43,0% |
| B | `hieu_doan_bai` | 78 | 26,0% |
| B | `lam_bai` | 21 | 7,0% |
| B | `ap_dung_thuc_te` | 12 | 4,0% |
| B | `van_hanh_lop` | 11 | 3,7% |
| B | `tuong_tac_ngoai_hoc` | 17 | 5,7% |
| B | `khac` | 32 | 10,7% |

**Đọc kết quả.** `hoi_sau` và `neu_y_rieng` cộng lại là 82/300 tin (27,3%). Nhãn B `hieu_khai_niem` và `hieu_doan_bai` chiếm 207/300 tin (69,0%). Nhãn `khac` tăng từ 4/50 ở mẫu thử lên 32/300 (10,7%) ở mẫu chính. Đây là phân bố model dự đoán, đang chờ kiểm bằng nhãn tay.

**Giả thuyết Chặng 2 có thể kiểm bằng nhãn.** Nhãn A giúp định nghĩa hành động tự xử lý kiến thức cho giả thuyết 1 và tách câu hỏi chủ động khỏi tin do nút sinh ra cho giả thuyết 2. Để kiểm hai giả thuyết, cần nối hành vi với dữ liệu video theo người và ngày học hoặc với cohort quay lại theo tuần. Mẫu 300 tin hiện chỉ ước tính phân bố tin, nên không dùng để kết luận về tỷ lệ quay lại hay xếp nhóm từng người.

**Bàn giao cho dashboard.** Biểu đồ phân bố dùng mẫu số 300 **tin**, không dùng 317 người hoạt động trong cửa sổ KPI. Trong mẫu 300 có 86 tin thuộc 17–30/11. Khi trình bày phân bố toàn mẫu, ghi rõ khoảng 16/09–30/11 và cách loại tài khoản trước lấy mẫu.
