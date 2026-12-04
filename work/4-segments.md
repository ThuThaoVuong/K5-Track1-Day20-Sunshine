# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | `so_ngay_hoat_dong` = 1 | 121 | 38,2% |
| Học đều | `so_ngay_hoat_dong` ≥ 2 **và** tin tự viết < 5 **và** trả lời bạn học AI = 0 **và** ý sổ < 2 | 167 | 52,7% |
| Học chủ động | `so_ngay_hoat_dong` ≥ 2 **và** (tin tự viết ≥ 5 **hoặc** trả lời bạn học AI ≥ 1 **hoặc** ý sổ ≥ 2) | 29 | 9,1% |

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: đối chiếu 29 mã thuộc nhóm Học chủ động với `work/clean/excluded_accounts.csv` (28 tài khoản dev / labcoach / hành vi bất thường). **Kết quả: không có mã nào trùng.** Tất cả 4 pro user chọn đều có `nhom_lop = AI20K Level 3-4`.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết N3 – trung bình) | Trợ giảng AI (tin tự viết / trả lời bạn học AI – trung bình) | Sổ hiểu bài (ý viết – trung bình) |
|---|---|---|---|
| Ghé qua | 0,31 | 0,84 tin tự viết · 0,01 trả lời | 0,18 |
| Học đều | 3,48 | 0,37 tin tự viết · 0,00 trả lời | 0,04 |
| Học chủ động | **6,79** | **8,14** tin tự viết · **0,66** trả lời | **2,21** |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## So với số đông

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1.
2.

**Đề xuất cho sản phẩm:**

**Sự kiện còn thiếu:**

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

> *Bản nháp (Dương), dựa trên số Chặng 2 đã kiểm chéo với Thảo, nhãn Chặng 3 (mẫu 300 tin) và phân nhóm Chặng 4. Còn chờ chân dung pro user.*

**Kết luận:** **Chưa đủ chứng cứ.** Preclass đang giúp một nhóm nhỏ học trọn một ngày học trước buổi lớp. Tính năng AI chưa cho thấy giúp người học hiểu bài hơn, nên chưa nên đầu tư theo hướng tăng số tin nhắn.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **45 người (14,2%)** có ít nhất 1 ngày học hoàn tất, tổng **63 ngày học** (North Star) | Người có ít nhất 1 cặp người × ngày học đạt cả hai điều kiện: có ≥1 video phát ≥90% độ dài (gộp đoạn trùng) **và** tự hỏi / trả lời bạn học AI / viết sổ trong cùng ngày học | 317 người hoạt động 17–30/11, đã lọc 28 tài khoản |
| **32,3%** người mở video xem hoàn thành ≥1 video. Giảm từ 42,4% (tuần 17–22) xuống 21,9% (tuần 23–29) | Người có ≥1 video phát ≥90% độ dài | 310 người mở video 17–30/11 |
| Người tự hỏi Snoop quay lại tuần sau **55,9%**, thấp hơn người không hỏi (**67,2%**). **31,4%** tin gửi AI là câu do nút tự điền | Quay lại = có ≥1 ngày hoạt động tuần 23–29/11. Tin tự điền = khớp 2 câu mở đầu do app sinh ra | Retention: 34 người tự hỏi và 125 người không tự hỏi, trong 159 người hoạt động tuần 17–22. Tin tự điền: 183/582 tin, 17–30/11 |
| Trong tin gửi AI, chỉ **20,3%** là hỏi sâu hoặc nêu ý riêng; **26,7%** là theo khuôn (bấm nút, đáp ngắn) | Nhãn A do model gắn (khớp nhãn chốt 21/30), áp lại luật 1 cho tin nút tự điền | Mẫu 300 tin ngẫu nhiên từ 2.049 tin đã lọc, 16/09–30/11 |

**Một đề xuất cho đội sản phẩm:** chưa mở rộng trợ giảng AI theo số tin. Ưu tiên hai việc:
1. Giữ người học qua 10% đầu video. Đây là chỗ bỏ dở mạnh nhất: số cặp còn xem tụt từ 96% xuống 87%, chưa kể 42% cặp mở video mà không phát.
2. Nối AI với Sổ hiểu bài: sau một lượt hỏi đáp, gợi ý người học viết lại ý vừa hỏi vào sổ. Như vậy AI đo được bằng việc người học tự giải thích, không chỉ bằng việc AI đã trả lời.

**Một điều tracking còn thiếu:** **kết quả câu hỏi bật lên giữa video** (người học chọn đáp án nào, đúng hay sai). Đây là dấu vết gần nhất với "hiểu bài", nhưng file 04 không ghi; chỉ biết người học trả lời sai khi họ bấm nút "Vì sao mình chọn sai câu này?". Có dữ liệu này thì mới so được người dùng AI và người không dùng có trả lời đúng nhiều hơn không.
