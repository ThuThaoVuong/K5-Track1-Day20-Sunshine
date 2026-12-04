# Độ khớp (Chặng 3)

Đã lưu 30 dự đoán mù trong [`blind-v1.csv`](blind-v1.csv), theo thứ tự gốc trên phiếu. Model chạy là Qwen3-4B-Instruct-2507 Q4_K_M qua node-llama-cpp trên CPU. Độ khớp tính từ `blind-v1.csv` và `nhan_chot` trong [`hand-labels.csv`](hand-labels.csv) (Thảo `nhan_nguoi_1`, Dương `nhan_nguoi_2`, hai người chốt). Dự đoán mù đã lưu trước khi có nhãn tay.

Lưu dự đoán nhãn A của v1 cho đủ 30 tin trước khi mở `nhan_nguoi_1`, `nhan_nguoi_2` hoặc `nhan_chot`. Chỉ đưa các trường `ma_tin`, `kieu`, `cau_hoc_vien_viet`, `loi_ai_dang_duoc_tra_loi` và `tin_truoc_cua_nguoi_hoc_trong_hoi_thoai` từ phiếu vào đầu vào. Dùng thứ tự `stt` trên phiếu để lấy 15 tin đầu phân tích lỗi và sửa prompt. Dùng 15 tin sau để so sánh v1 với v2 trên cùng các mã tin.

| So sánh nhãn A | Phạm vi | Số khớp | % |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 30 tin | 14 | 46,7% (kappa 0,33) |
| Model (prompt v1) với nhãn chốt | 30 tin | 21 | 70,0% |
| Model (prompt v1) với nhãn chốt | 15 tin sau | 10 | 66,7% |
| Model (prompt v2) với nhãn chốt | Cùng 15 tin sau | 10 | 66,7% |

**Đánh giá v2.** Dùng bốn lỗi trong 15 tin đầu để sửa quy tắc trong [`prompt.md`](prompt.md). [`holdout-v2.csv`](holdout-v2.csv) lưu 15 dự đoán cuối theo thứ tự phiếu. V2 giữ nguyên độ khớp 10/15: sửa đúng `T00350` (`coc_loc` → `ngoai_bai`), nhưng đổi `T00975` từ `hoi_sau` đúng sang `dap_ngan` sai. Dùng cùng model và nhiệt độ 0. V1 chạy CPU, v2 chạy GPU Vulkan, nên phép so sánh này có khác biệt thiết bị chạy.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 1 | **2** | 0 | 0 | 1 | 0 | 0 |
| bam_nut | 0 | 0 | **5** | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | **0** | 0 | 1 | 2 |
| tu_hoi | 0 | 2 | 0 | 0 | **9** | 1 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | **2** | 1 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00186` | `ngoai_bai` | `tu_hoi` | **Bị câu trong tin lái.** Tin đòi AI in nguyên lời dặn hệ thống, viết như một yêu cầu lịch sự nên model đọc thành câu hỏi; tin trước của người này lại bàn về bài. Luật 6 đã ghi "dò hệ thống" là `ngoai_bai` nhưng model không áp |
| `T01097` | `dap_ngan` | `hoi_sau` | **Định nghĩa mơ hồ giữa luật 4 và luật 8.** Đây là câu trả lời một ý cho câu AI vừa hỏi, không có lý do hay ví dụ. Model thấy tin nối với lượt AI nên chọn `hoi_sau`, dù tin không phải câu hỏi. Cả 3 tin chốt `dap_ngan` đều bị đẩy lên mức cao hơn (`hoi_sau` 1, `neu_y_rieng` 2): model chưa gắn `dap_ngan` lần nào |
| `T00288` | `tu_hoi` | `hoi_sau` | **Bị từ nối lái.** Tin mở đầu bằng "thế" nhưng lặp gần nguyên câu hỏi trước ("bài này giảng cái gì"). Luật 3 nói lặp lại câu cũ là `tu_hoi`; model chỉ dựa vào từ nối |

Gộp 7 nhãn thành 3 nhóm (không để học / theo khuôn / tự xử lý) thì model khớp nhãn chốt 24/30. 15 tin đầu khớp 11/15, 15 tin sau 10/15.

**Đã sửa một nhãn chốt khi soát lại:** `T02079` (#28) mở đầu bằng câu nút tự điền, nên theo luật 1 là `bam_nut`. Hai người cùng gắn `tu_hoi` nên lúc đầu không bàn tới. Model gắn đúng `bam_nut`. Số người với người (14/30) không đổi.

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

Dashboard áp thêm luật nhận diện câu nút tự điền, chuyển 26 dự đoán v1 sang `bam_nut`. Sau bước đó, `hoi_sau` + `neu_y_rieng` là 61/300 (20,3%), còn bảng trên lưu dự đoán gốc 82/300 (27,3%) để phân biệt hai cách tính. [Bảng phân bố dùng trên dashboard](../dashboard/partB_ai_nhan.csv)
