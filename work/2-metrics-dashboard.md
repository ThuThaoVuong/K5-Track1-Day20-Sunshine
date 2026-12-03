# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
Script: [dashboard/build_partB.py](dashboard/build_partB.py). Bảng tổng hợp `dashboard/partB_*.csv` chỉ chứa số, không có chữ người học. Đã lọc 28 tài khoản theo `work/clean/excluded_accounts.csv` (N1); script tự đọc file này.

- **Video:** *(chờ `work/clean/user_video.csv` của Thảo, theo luật "xem hết" ở N3)*. Biểu đồ dự kiến: trục ngang là % độ dài video, trục dọc là số người còn xem tới mốc đó.
- **Trợ giảng AI: người học hỏi ở đoạn nào?** ![](dashboard/partB_ai_vi_tri.png)
  - 2.049 tin của 295 người. **25,7% là tin bấm nút** (bôi đen slide hoặc "Vì sao mình chọn sai câu này?"), tách theo câu mở đầu cố định.
  - Có 1.340 tin hỏi dưới video ghi được vị trí. Tin dồn vào **giây 150–210** của bài: 31,6% số tin. Riêng tin bấm nút còn dồn hơn: 46,7% nằm ở khúc này. Có thể đây là chỗ slide có câu gợi ý để bôi đen.
  - **19,5% tin gửi ở giây 0–30**, gần như toàn bộ là tin tự gõ (254/261): hỏi trước khi xem hoặc lúc video chưa phát. Chưa kết luận đây là chỗ vướng; cần đọc nhãn Chặng 3 xem có phải chào hỏi, hỏi chung kiểu "bài này giảng gì" không.
  - Số tin giảm mạnh theo ngày học: ngày 1 có 497 tin (100 người), ngày 4 có 485 tin, từ ngày 10 trở đi dưới 65 tin mỗi ngày.
- **Sổ hiểu bài, từ ngày ra mắt 17/11:** ![](dashboard/partB_so_hieu_bai.png)
  - Phễu cả giai đoạn: **115 người mở sổ → 25 người viết và được Snoop nhận xét (21,7%) → 15 người viết lại sau nhận xét (60% số người viết)**.
  - Ngày 27/11 vọt lên 45 người mở sổ, các ngày khác 4–11 người. Cùng ngày đó số người vào app cũng tăng (69 người). Có thể do lớp nhắc dùng sổ; data không ghi lý do.
  - Mẫu số của phễu là số người mở sổ. Tỷ lệ "dùng sổ" trên người hoạt động từ 17/11 chờ Thảo chốt N4.

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
