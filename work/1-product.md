# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập Preclass, vào **Lớp học AI**, chọn một module AI LLM Foundation, chọn bài AI là gì *(Thảo)* | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`). `04_video_events`: `video_opened` khi bấm vào bài. `03_videos` chỉ là danh mục để tra bài | 02: `su_kien`, `man_hinh`, `thiet_bi`, `thoi_diem_vn`. 04: `video`, `mo_tu_giay`. 03: `ngay_hoc`, `bai`, `do_dai_giay` | **Được:** vào app lúc nào, bằng thiết bị gì, mở màn Lớp học AI, mở video nào (nối 03 ra ngày học, bài). **Không:** thao tác chọn module, chọn bài trên menu không có dòng riêng, chỉ thấy khi video được mở. `video_opened` chỉ là bấm mở, chưa chứng minh có xem |
| Xem video ít nhất 3 phút, theo dõi các thao tác phát, dừng, tua video; trả lời câu hỏi bật lên *(Thảo)* | `04_video_events`: `video_segments_flushed` (mỗi lần dừng, chuyển tab, rời trang, hết video), `video_seeked`, `video_ended` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat`, `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Được:** đoạn nào đã phát (gộp đoạn trùng chia `do_dai_giay` ở file 03 ra % đã xem), dừng, tua tới đâu. **Không:** câu trả lời câu hỏi bật lên (đúng hay sai) không được ghi; chỉ biết có tua vượt câu hỏi (`tua_qua_cau_hoi = 1`). **Có thể nói sai:** đoạn phát lúc tab ẩn (`ly_do_ghi = hidden`) vẫn tính là đã phát dù có thể không ai xem; `video_ended` có thể do tua tới cuối |
| Hỏi Snoop một câu *(Dương)* | `05_tutor_chat`: 1 dòng, `kenh = video_question`, `kieu = question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay` | **Được:** hỏi gì, ở đâu trong bài, AI đáp gì. **Không:** có đọc, có hiểu câu trả lời không. Bấm mốc giờ Snoop gợi ý (nếu được ghi) chỉ thành `video_seeked` ở file 04, không nối được với câu trả lời. |
| Bôi đen câu gợi ý trên slide, bấm hỏi *(Dương)* | `05_tutor_chat`: 1 dòng `kieu = question`, giống hệt câu tự gõ | `cau_hoc_vien_viet` mở đầu "giải thích giúp mình đoạn này trong bài giảng: …" | **Có thể nói sai:** không có cột đánh dấu tin do nút sinh ra, chỉ tách được nhờ câu mở đầu (423/2.049 tin ≈ 21%). Không tách thì số câu "tự hỏi" bị thổi phồng. Bôi đen mà không bấm hỏi thì không có dấu vết. |
| Mở Sổ hiểu bài, viết 1 ý, nhờ Snoop nhận xét *(Dương)* | `08_notebook_events`: `so_hieu_bai_opened` → `so_hieu_bai_reviewed` → `so_hieu_bai_closed`. `07_notebook_entries`: 1 dòng cho ý đã viết | 08: `module`, `so_y_da_viet`, `lan_nho_nhan_xet`, `so_giay`. 07: `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | **Được:** viết ý nào, nhờ nhận xét mấy lần, Snoop bảo sửa gì. **Không:** các bản viết trước (07 chỉ giữ bản cuối). **Có thể nói sai:** `closed` chỉ có 19 dòng so với 487 dòng `opened`, nên không đo được thời gian mở sổ. |
| Hỏi đích danh Snoop và xem ai thực sự trả lời *(Thịnh, đối chiếu log)* | `05_tutor_chat`: `kenh = video_question` | `agent_duoc_goi`, `agent_tra_loi`, `vi_tri_trong_video_giay` | Hai trường agent phân biệt người được gọi và người trả lời. Vị trí có thể trống, nên chỉ tính được vị trí hỏi khi có dữ liệu. |
| Trả lời một lời của bạn học AI *(Thịnh, đối chiếu log)* | `05_tutor_chat`: `kenh = video_discussion_reply`. Nối `dang_tra_loi_loi_ai_ma` với `loi_ai_ma` ở `06_ai_classmate_messages` theo cùng `ma_hv` khi có mã. | 05: `kieu`, `dang_tra_loi_loi_ai_ma`. 06: `agent`, `loi_ai_ma`, `thoi_diem_vn` | File 06 ghi lời AI hiện ra và có thể lặp khi xem lại. File 05 ghi phản hồi người học đã gửi. Đếm lượt hiện như lượt trả lời sẽ làm tăng giả mức tham gia. |

**Câu hỏi Snoop và câu trả lời** (Thảo): ![](./img/snoop-thao.png)

**Câu hỏi Snoop và câu trả lời** (Dương): ![](./img/snoop-duong.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: **Có.** Hỏi "ML khác gì LLM" (Ngày 1, Phần 1). Snoop nói rõ LLM là một họ mô hình *trong* ML, cho ví dụ "lọc thư rác là ML nhưng không cần LLM", và chỉ mốc 02:20, 02:45 để xem lại.

**Câu hỏi Snoop và câu trả lời** (Thịnh): ![](./img/snoop-thinh.png)

## Core Action Card (Bước 2)

**Core job của người học:** hiểu đủ nội dung ngày học N trước buổi lớp N để theo kịp: tự giải thích được ý chính, biết mình còn vướng chỗ nào.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| **Cả Preclass** | Người học · học xong · một ngày học N · **xong** khi có ít nhất 1 video ngày N đạt ≥90% độ dài (luật N3) **và** tự xử lý ít nhất 1 ý trong cùng ngày học: tự hỏi hoặc hỏi sâu với AI, nêu ý khi trả lời bạn học AI, hoặc viết 1 ý vào sổ | Tự giải thích đúng 1 ý chính (gần nhất: bản viết trong sổ được Snoop nhận xét không còn phần "nên sửa") | Mở app, mở video chỉ cho thấy app được dùng. Giá trị là hiểu bài, nên phải có cả tiếp nhận (xem) lẫn tự xử lý (hỏi, giải thích) |
| **Xem video** | Người học · xem · 1 video của ngày đang học · **xong** khi phần đã phát (gộp đoạn trùng) ≥ **90%** `do_dai_giay` (N3) | Nắm được nội dung. Lẽ ra đo bằng trả lời đúng câu hỏi bật lên, nhưng data không ghi câu trả lời | `video_opened` chỉ là bấm mở; `video_ended` có thể do tua tới cuối; đoạn phát lúc tab ẩn (`hidden`) có thể không ai xem |
| **Trợ giảng AI** | Người học · *tự* hỏi chỗ vướng (bỏ tin do nút tự điền) hoặc trả lời bạn học AI · về đoạn đang học · **xong** khi đi tiếp được: hỏi sâu cùng ý, nêu ý riêng, hoặc xem tiếp mà không hỏi lại y câu cũ | Chỗ vướng được gỡ. Không có dấu vết trực tiếp, phải suy từ hành vi sau câu trả lời | "AI đã trả lời" là output. Nhiều tin có khi do AI trả lời chưa trúng; khoảng 21% tin là do nút bôi đen tự điền |
| **Sổ hiểu bài** | Người học · viết lại bằng lời mình · 1 ý chính (`y_chinh`) · **xong** khi được Snoop nhận xét, và đã sửa nếu Snoop chỉ ra chỗ sai | Nhận xét không còn phần "nên sửa", hoặc trả lời đúng khi ôn tập | Mở tab chưa phải là học: 115 người mở sổ, chỉ 27 người viết ít nhất 1 ý |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **"học xong một ngày học"** thường xảy ra **theo đợt: nội dung ngày học N dồn vào ±1 ngày quanh một ngày đỉnh, đỉnh nhích lên khoảng một ngày học mỗi ngày, chủ yếu vào ngày thường, buổi sáng**, vì người học vào để chuẩn bị cho đúng buổi lớp sắp tới. Vì vậy nhịp đo hợp là **theo ngày học / theo tuần**, không phải **DAU**.

**Quan sát từ data** (`02_app_sessions`, `04_video_events` nối `03_videos`). Đã lọc 28 tài khoản theo danh sách chung `work/clean/excluded_accounts.csv` (N1).

- **Vào theo đợt:** 580 người, 1.899 phiên từ 25/09. Chỉ tính những tuần có vào app: **69,5%** số tuần đó người học vào đúng 1 ngày. Số này chỉ đếm `session_started` ở file 02, toàn kỳ từ 25/09. Metric 5 của Chặng 2 ra 1,92 ngày/người/tuần vì đếm dấu vết ở mọi file và chỉ trong 17–30/11. Số người mỗi ngày trung vị 20 nhưng vọt lên **173 vào 9/11**.
- **Ngày thường, buổi sáng:** thứ Hai đến thứ Sáu chiếm **85,7%** số phiên; khung 6–11h chiếm **38,9%**.
- **Nội dung ngày N xem quanh ngày đỉnh** (đợt tháng 11):

  | Ngày học | 1 | 3 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 13 | 14 | 15 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Ngày đỉnh | 9/11 | 11/11 | 12/11 | 13/11 | 14/11 | 16/11 | 17/11 | 18/11 | 19/11 | 21/11 | 26/11 | 27/11 |
  | % lượt mở trong ±1 ngày quanh đỉnh | 30% | 59% | 58% | 61% | 52% | 79% | 67% | 60% | 49% | 39% | 60% | 60% |

**Có khớp với điều đoán không?** Phần lớn khớp. Điều không đoán trước: **22,7%** lượt mở là học bù, muộn hơn 7 ngày so với đỉnh. Tuần 23–30/11, nội dung được mở nhiều nhất lại là ngày học 1: có thể là người vào muộn, hoặc ôn lại. Data không có lịch lớp nên chưa phân biệt được.
