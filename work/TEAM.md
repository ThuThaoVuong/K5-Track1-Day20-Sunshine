# Sunshine

| | Họ tên | GitHub | Vai chính |
|---|---|---|---|
| Người 1 | Vương Thu Thảo | ThuThaoVuong | **Data & số liệu**: làm sạch, metric, ngã rẽ, phân nhóm |
| Người 2 | Nguyễn Ánh Dương | nganhduong123 | **Sản phẩm & trình bày**: Chặng 1, dashboard, insight, trả lời sếp |
| Người 3 | Đinh Lê Thịnh | ThinkLee04 | **Gắn nhãn & đọc định tính**: Chặng 3, nhãn A cho pro user, insight pro user |

## Ai làm phần nào

| Phần | Người làm chính | Người soát |
|---|---|---|
| Chặng 1 · Dùng thử app, bản đồ dấu vết | Cả ba (mỗi người tự dùng thử, góp ≥ 2 dòng dấu vết + 1 ảnh Snoop) | Nguyễn Ánh Dương gộp |
| Chặng 1 · Core Action Card, kết luận nhịp | Nguyễn Ánh Dương | Vương Thu Thảo |
| Chặng 2 · Bộ metric, retention, 3 giả thuyết | Vương Thu Thảo | Nguyễn Ánh Dương |
| Chặng 2 · Làm sạch data, 5 ngã rẽ, kiểm tay, đối chiếu AI | Vương Thu Thảo | Đinh Lê Thịnh |
| Chặng 2 · Dashboard (A, B, C) và 3 insight | Nguyễn Ánh Dương | Vương Thu Thảo |
| Chặng 3 · Gắn tay 30 tin | Vương Thu Thảo (`nhan_nguoi_1`) + Nguyễn Ánh Dương (`nhan_nguoi_2`), gắn riêng; hai người chốt `nhan_chot` | Đinh Lê Thịnh không xem trước khi chạy prompt v1 |
| Chặng 3 · Bộ nhãn B, prompt, chạy model, độ khớp | Đinh Lê Thịnh | Nguyễn Ánh Dương |
| Chặng 4 · Phân nhóm, bảng so ba tính năng, chọn 4 pro user | Vương Thu Thảo | Đinh Lê Thịnh |
| Chặng 4 · Gắn nhãn A cho mọi tin của 4 pro user | Đinh Lê Thịnh | Vương Thu Thảo |
| Chặng 4 · Chân dung pro user | Nguyễn Ánh Dương (pro user 1, 2) + Đinh Lê Thịnh (pro user 3, 4) | Chéo nhau |
| Chặng 4 · 2 insight pro user, đề xuất, sự kiện còn thiếu | Đinh Lê Thịnh | Nguyễn Ánh Dương |
| Chặng 4 · Trả lời sếp | Nguyễn Ánh Dương | Cả ba duyệt |
| `AI_SUPPORT_LOG.md` | Mỗi người tự ghi các dòng của phần mình | Nguyễn Ánh Dương rà cuối |

Ba người đều phải bảo vệ được mọi phần.

---

## Chi tiết từng người

### Vương Thu Thảo · Data & số liệu

Sở hữu file/mục: `work/2-metrics-dashboard.md` từ đầu tới hết mục **Đối chiếu với AI**; `work/scripts/` (code); `work/clean/` (bảng đã tổng hợp, chỉ mã, không chữ người học); `work/4-segments.md` mục **Định nghĩa nhóm** và **So sánh ba tính năng**.

1. **Chặng 1:** tự dùng thử app, góp ≥ 2 dòng bản đồ dấu vết (ưu tiên bước video: mở, xem 3 phút, câu hỏi bật lên → file 04) + ảnh `work/img/snoop-thao.png`.
2. **Lọc tài khoản (N1) — làm đầu tiên, vì hai người kia phụ thuộc:**
   - Soi `01_learners.csv` theo `nhom_lop` (nghi vấn: `dev` 5, `labcoach-k3` 21, `(không ghi)` 53) và hành vi lạ ở 05 (nhắn rất nhiều, câu thử hệ thống).
   - Xuất `work/clean/excluded_accounts.csv` (cột `ma_hv,ly_do`) và báo nhóm. Đây là **danh sách lọc chung duy nhất**, Nguyễn Ánh Dương và Đinh Lê Thịnh chỉ đọc, không tự lọc theo cách khác.
3. **Bộ metric 6–8** (≥ 1 activation, engagement, retention đủ 6 thành phần, North Star, chỉ số canh chừng, mỗi tính năng ≥ 1 metric), ghi output/outcome, 3 giả thuyết. Chốt nhanh với Nguyễn Ánh Dương trước khi dựng dashboard.
4. **Năm ngã rẽ N1–N5**, mỗi ngã rẽ có số theo cả hai phương án. Trong đó N2 phải xử lý chuyện mỗi file bắt đầu ghi một ngày khác nhau; N3 phải gộp đoạn trùng; N4 mẫu số tính từ 17/11.
5. **Kiểm tay** 10 cặp người × video (ghi hạt giống ngẫu nhiên) và **đối chiếu AI** 2 câu hỏi (dán nguyên câu trả lời).
6. **Xuất bảng cho người khác dùng** vào `work/clean/`:
   - `user_video.csv` (người × video, % đã xem, xem hết theo luật N3);
   - `user_summary.csv` (mỗi người: số ngày hoạt động, số video xem hết, số tin tự viết, số lần trả lời bạn học AI, số ý viết trong sổ…);
   - `daily.csv` (số theo ngày cho dashboard).
7. **Chặng 3:** gắn tay 30 tin vào cột `nhan_nguoi_1` (không dùng AI, không xem bài Nguyễn Ánh Dương), rồi cùng Nguyễn Ánh Dương chốt.
8. **Chặng 4 · Phân nhóm:** đặt ngưỡng 3 nhóm (Ghé qua / Học đều / Học chủ động) từ `user_summary.csv`, ra số người, % trên người hoạt động, bảng so ba tính năng; chọn 4 pro user, kiểm nhóm lớp của từng người, xuất `work/clean/segments.csv` và danh sách 4 mã pro user.

### Nguyễn Ánh Dương · Sản phẩm & trình bày

Sở hữu file/mục: `work/1-product.md`; `work/2-metrics-dashboard.md` từ mục **Dashboard** trở xuống (A, B, C, Ba insight); `work/dashboard/`; `work/4-segments.md` mục **Trả lời sếp** và chân dung pro user 1, 2.

1. **Chặng 1:** tự dùng thử app, góp ≥ 2 dòng dấu vết (ưu tiên bước Sổ hiểu bài → 07, 08 và bước bôi đen slide) + ảnh `work/img/snoop-duong.png`. **Gộp** bản đồ dấu vết của cả ba (≥ 5 dòng, có ít nhất một chỗ dấu vết có thể nói sai).
2. **Core Action Card** cho cả Preclass và 3 tính năng, giải thích vì sao "mở video", "nhắn AI" chưa phải core action.
3. **Kết luận nhịp** + quan sát từ `02_app_sessions.csv` / `04_video_events.csv` (vào app ngày nào, giờ nào, nội dung `ngay_hoc` N được xem vào ngày nào). Chuyển kết luận nhịp cho Vương Thu Thảo dùng ở retention / N5.
4. **Chặng 3:** gắn tay 30 tin vào cột `nhan_nguoi_2` (không dùng AI, không xem bài Vương Thu Thảo), rồi cùng Vương Thu Thảo chốt.
5. **Dashboard** (đọc số từ `work/clean/` của Vương Thu Thảo và `labels.csv` của Đinh Lê Thịnh, không tự tính lại theo luật khác):
   - A: tối đa 6 thẻ, ≥ 1 thẻ outcome, mỗi thẻ có định nghĩa + mẫu số + so với gì; thẻ "dùng trợ giảng AI" ghi rõ có tính `bam_nut` / `coc_loc` không;
   - B: video bỏ dở ở đâu (đường giữ chân theo % độ dài), trợ giảng AI hỏi ở đâu (scatter vị trí × ngày học) + biểu đồ mức chủ động từ Chặng 3, Sổ hiểu bài theo ngày từ 17/11;
   - C: phân nhóm (từ `segments.csv`).
   - Xuất `work/dashboard/dashboard.png` + file nguồn (chỉ bảng tổng hợp).
6. **Ba insight** (≥ 1 insight kiểm một giả thuyết của Vương Thu Thảo).
7. **Chặng 4:** đọc và viết chân dung **pro user 1, 2** (log 04, 05, 07, 08 + nhãn A do Đinh Lê Thịnh gắn; tự chấm 5 câu trả lời AI mỗi người).
8. **Trả lời sếp** (≤ 1 trang): kết luận, 3 con số kèm định nghĩa + mẫu số, 1 đề xuất, 1 điều tracking còn thiếu. Cả ba duyệt trước khi nộp.

### Đinh Lê Thịnh · Gắn nhãn & đọc định tính

Sở hữu file/mục: toàn bộ `work/3-labeling/` trừ hai cột nhãn tay; `work/4-segments.md` mục chân dung pro user 3, 4, **So với số đông**, **Insight**, **Đề xuất**, **Sự kiện còn thiếu**.

1. **Chặng 1:** tự dùng thử app, góp ≥ 2 dòng dấu vết (ưu tiên bước hỏi Snoop và trả lời bạn học AI → 05, 06) + ảnh `work/img/snoop-thinh.png`.
2. **Trong lúc chờ danh sách lọc:** soạn khung prompt v1 với bộ nhãn A (vai, định nghĩa, 11 luật phân xử, ngữ cảnh, định dạng đầu ra `ma_tin,nhan_A,nhan_B,ly_do_ngan`, câu chống tiêm lệnh).
3. **Bộ nhãn B:** sau khi có `excluded_accounts.csv`, lấy ngẫu nhiên 50 tin (ghi hạt giống), dựng 5–8 nhãn, mỗi nhãn đủ định nghĩa, 2 ví dụ (mã tin), 1 trường hợp dễ nhầm → `codebook-B.md`.
4. **Chạy model** trên mẫu 300 tin đã lọc (ghi hạt giống, tên model) → `labels.csv` (chỉ mã tin và nhãn).
5. **Độ khớp:** chạy model trên 30 tin của phiếu tay **trước khi xem nhãn tay**, rồi so với `nhan_chot`; bảng nhầm lẫn; 3 tin sai kèm lý do; sửa prompt bằng 15 tin đầu, đo lại trên 15 tin sau → `prompt.md` (v1, v2), `agreement.md`. Ghi số khớp người–người (lấy từ Vương Thu Thảo, 2) để so.
6. **Phân bố nhãn A, B** trên mẫu 300 → gửi Nguyễn Ánh Dương bảng tổng hợp cho biểu đồ phần B; ghi giả thuyết nào của Vương Thu Thảo kiểm được bằng nhãn.
7. **Chặng 4:** khi Vương Thu Thảo chốt 4 pro user, gắn nhãn A cho **mọi tin** của 4 người (dùng prompt v2) → `work/3-labeling/pro-user-labels.csv` (chỉ mã tin, mã người, nhãn). Đọc và viết chân dung **pro user 3, 4**.
8. **Insight pro user** (2 insight, mỗi insight ≥ 2 mã tin từ ≥ 2 người khác nhau, trích < 20 chữ), so với số đông, 1 đề xuất, 1 sự kiện còn thiếu. Kết luận: pro user sâu thật hay chỉ nhắn nhiều.

---

## Chỗ giao nhau (ai đưa gì cho ai)

| Thứ tự | Đầu ra | Người làm | Người dùng | Ghi chú |
|---|---|---|---|---|
| 1 | `work/clean/excluded_accounts.csv` | Vương Thu Thảo | Nguyễn Ánh Dương, 3 | Làm đầu tiên. Đổi danh sách thì báo cả nhóm |
| 2 | Kết luận nhịp | Nguyễn Ánh Dương | Vương Thu Thảo | Dùng cho retention và N5 |
| 3 | Bộ metric đã chốt | Vương Thu Thảo | Nguyễn Ánh Dương | Để chọn thẻ KPI |
| 4 | `nhan_chot` 30 tin | Vương Thu Thảo + 2 | Đinh Lê Thịnh | Đinh Lê Thịnh chạy prompt v1 trước khi xem |
| 5 | `work/clean/user_video.csv`, `user_summary.csv`, `daily.csv` | Vương Thu Thảo | Nguyễn Ánh Dương | Số dashboard lấy từ đây |
| 6 | `labels.csv` + bảng phân bố nhãn | Đinh Lê Thịnh | Nguyễn Ánh Dương | Biểu đồ trợ giảng AI, thẻ "dùng AI" |
| 7 | `segments.csv` + 4 mã pro user | Vương Thu Thảo | Nguyễn Ánh Dương, 3 | Phần C dashboard, chân dung pro user |
| 8 | `pro-user-labels.csv` | Đinh Lê Thịnh | Nguyễn Ánh Dương | Chân dung pro user 1, 2 |

## Quy tắc làm việc để không giẫm chân nhau

- **Mỗi người chỉ sửa file/mục mình sở hữu** (ghi ở trên). Muốn sửa phần người khác thì nhắn người đó hoặc để bình luận.
- File dùng chung (`2-metrics-dashboard.md`, `4-segments.md`): chỉ sửa trong mục của mình; `git pull` trước khi sửa, commit nhỏ và đẩy sớm.
- Mỗi người làm trên nhánh riêng (`thao`, `duong`, `thinh`), gộp vào `main` qua pull request; người soát duyệt.
- Một con số chỉ có **một nguồn**: số liệu lấy từ `work/clean/` hoặc `work/3-labeling/`, không ai tự tính lại theo luật khác.
- Không chép chữ dài của người học vào `work/`; trích < 20 chữ, dẫn bằng mã tin. Không sửa file trong `data/` (trừ hai cột nhãn tay trên phiếu).
- Gắn tay 30 tin: Vương Thu Thảo và Nguyễn Ánh Dương làm riêng, không dùng AI, không nhìn bài nhau.
- Trước khi nộp: cả ba đọc lại toàn bộ bài và tự trả lời được câu "số này tính từ file nào, bằng luật nào, sao không tính cách khác" cho mọi con số. Hạn: **23:59 thứ Sáu, 4/12/2026**.
