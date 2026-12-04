# Chặng 2 · Đo và dựng dashboard

> **Phạm vi phân tích:** dữ liệu Preclass đến 30/11/2026, giờ Việt Nam. Tất cả số liệu dưới đây áp dụng danh sách lọc chung `work/clean/excluded_accounts.csv` (loại 28 tài khoản), còn **2.087 tài khoản**. Với các so sánh giữa tính năng, chọn cửa sổ chung **17/11–30/11/2026** vì đây là ngày sớm nhất tất cả các file sự kiện liên quan đều đã bắt đầu ghi nhận.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation 7 ngày** | Trong nhóm có phiên `session_started` đầu tiên từ 06/10 trở đi, tỷ lệ có ít nhất một cặp người × video đạt ≥90% độ dài trong vòng 7 ngày từ phiên đầu tiên. Kết quả: **154/580 = 26,6%**. | `02_app_sessions.csv`: `su_kien`, `thoi_diem_vn`, `ma_hv`; `04_video_events.csv`: `su_kien`, `cac_doan_da_xem`, `video`, `thoi_diem_vn`; `03_videos.csv`: `do_dai_giay`. | Outcome proxy | Mở app chưa chứng minh nhận được giá trị; hoàn thành phần lớn video là dấu hiệu gần hơn với việc bắt đầu học có ích. Ngày tạo tài khoản không dùng làm mốc vì tài khoản được nhập hàng loạt. |
| 2 | **Tỷ lệ người xem hoàn thành video** | Người có ít nhất một video đạt ≥90% phần phát đã gộp đoạn trùng / người có mở ít nhất một video trong cửa sổ chung. **100/310 = 32,3%**. | `04_video_events.csv`: `ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`; `03_videos.csv`: `video`, `do_dai_giay`. | Outcome proxy | Đo tiến độ tiếp nhận bài tốt hơn `video_opened` hoặc `video_ended` đơn lẻ. Không khẳng định người học tập trung hay hiểu bài. |
| 3 | **Người học tự đặt câu hỏi cho AI** | Người có ít nhất một tin `kieu=question` do người học tự viết (loại hai mẫu câu tự điền từ nút) / 317 người hoạt động trong cửa sổ chung. **82/317 = 25,9%**. | `05_tutor_chat.csv`: `ma_hv`, `thoi_diem_vn`, `kieu`, `cau_hoc_vien_viet`. | Output | Cho biết mức tiếp cận trợ giảng chủ động. Không coi số tin nhắn hoặc tin tự điền là giá trị học tập. |
| 4 | **Người học viết Sổ hiểu bài** | Người có ít nhất một bản ghi trong Sổ / người hoạt động từ ngày ra mắt trong cửa sổ chung. **27/317 = 8,5%**. | `07_notebook_entries.csv`: `ma_hv`, `tao_luc_vn`, `hoc_vien_viet`; đối chiếu `08_notebook_events.csv`: `su_kien`. | Output gần outcome | Viết lại ý bằng lời mình là hành động học sâu hơn mở tab. Chưa khẳng định bản viết đúng nếu chưa đánh giá nội dung. |
| 5 | **Engagement – số ngày hoạt động trung bình/tuần** | Số ngày khác nhau có ít nhất một dấu vết hoạt động trong tuần / số người hoạt động tuần đó. Tuần 17–22/11: **1,92 ngày/người**; tuần 23–29/11: **1,76 ngày/người**. | `02_app_sessions.csv`, `04_video_events.csv`, `05_tutor_chat.csv`, `06_ai_classmate_messages.csv`, `08_notebook_events.csv`: `ma_hv`, `thoi_diem_vn`. Gộp trùng người-ngày giữa các file. | Output | Đo tần suất quay lại theo nhịp tuần, phù hợp hơn đếm phiên vì một người có thể mở nhiều phiên trong cùng ngày. |
| 6 | **Weekly retention tuần kế tiếp** | Trong 159 người có hoạt động ở tuần 17–22/11, có **103 người** tiếp tục có ít nhất một hoạt động ở tuần 23–29/11: **103/159 = 64,8%**. | Các file sự kiện `02`, `04`, `05`, `06`, `08`: `ma_hv`, `thoi_diem_vn`. | Outcome hành vi | Cho biết người đã hoạt động có quay lại ở tuần kế tiếp không, thay vì đếm số phiên đơn thuần. |
| 7 | **North Star – số ngày học hoàn tất có tự xử lý kiến thức** | Một ngày học được tính khi cùng `ma_hv` + `ngay_hoc` có ít nhất một video đạt ≥90% và có ít nhất một hành động tự xử lý: câu hỏi người học tự viết/trả lời bạn học AI hoặc viết Sổ. Trong cửa sổ chung: **63 ngày học hoàn tất, thuộc 45 người học**. | `03_videos.csv`: `video`, `ngay_hoc`, `do_dai_giay`; `04_video_events.csv`: đoạn đã xem; `05_tutor_chat.csv`: `ngay_hoc`, `kieu`, `cau_hoc_vien_viet`; `07_notebook_entries.csv`: `ngay_hoc`, `ma_hv`. | Outcome proxy | Kết hợp tiếp nhận bài và tự xử lý kiến thức, gần với core value hơn số lượt mở hoặc số tin AI. Đây vẫn là proxy, không phải đo trực tiếp mức hiểu. |
| 8 | **Guardrail – tỷ lệ câu hỏi AI tự điền** | Số tin chat khớp hai mẫu câu tự điền / tổng tin chat trong cửa sổ chung. **183/582 = 31,4%**. | `05_tutor_chat.csv`: `cau_hoc_vien_viet`, `ma_tin`, `thoi_diem_vn`. Hai mẫu bắt đầu bằng “giải thích giúp mình đoạn này trong bài giảng:” và “Vì sao mình chọn sai câu này?”. | Guardrail | Nếu chỉ tối ưu số câu hỏi AI, số liệu có thể tăng do nút tự điền chứ không phải nhu cầu chủ động. Theo dõi để tránh thổi phồng engagement AI. |

**Activation:** sự kiện bắt đầu = `session_started` đầu tiên quan sát được từ 06/10/2026; sự kiện activation = có ít nhất một cặp người × video đạt ≥90%; khung thời gian = 7 ngày kể từ phiên đầu tiên. Có 580 người trong cohort và 154 activation (26,6%).

**Retention (6 thành phần):**
1. **Ai:** người học còn lại sau lọc N1, có hoạt động trong tuần 17–22/11.
2. **Mốc bắt đầu:** tuần hoạt động đầu tiên trong cửa sổ phân tích 17–22/11, không dùng ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có ít nhất một dấu vết hoạt động ở tuần kế tiếp.
4. **Nhịp:** tuần, phù hợp nhịp học theo đợt/ngày học, không dùng DAU làm kết luận chính.
5. **Kỳ đo:** tuần kế tiếp, 23–29/11/2026.
6. **Mẫu số:** 159 người hoạt động trong tuần 17–22/11; tử số 103 người quay lại, retention 64,8%.

**North Star:** 63 ngày học hoàn tất có tự xử lý kiến thức trong 17–30/11. **Chỉ báo sớm:** tỷ lệ người hoạt động có ít nhất một video đạt ≥90%. **Chỉ số canh chừng:** tỷ lệ tin chat tự điền (31,4%), để tránh tối ưu số tin AI mà không tăng hành vi chủ động.

## Ba giả thuyết

1. Người học hoàn thành ít nhất 90% video của một ngày học thì có khả năng thực hiện thêm hành động tự xử lý kiến thức trong cùng ngày học cao hơn, vì họ đã tiếp nhận phần lớn nội dung trước khi hỏi hoặc viết lại.
2. Người học tự viết câu hỏi cho Snoop (không tính câu hỏi do nút tự điền) thì có khả năng quay lại học ở tuần kế tiếp cao hơn, vì câu hỏi chủ động có thể phản ánh nhu cầu giải quyết vướng mắc thực sự.
3. Người học viết ít nhất một ý trong Sổ hiểu bài thì có số ngày hoạt động ở tuần kế tiếp cao hơn người chỉ mở tab, vì việc diễn đạt lại bằng lời mình đòi hỏi xử lý kiến thức sâu hơn.

## Lọc tài khoản (Bước 2)

Dùng duy nhất `work/clean/excluded_accounts.csv`; loại **28/2.115** tài khoản: 5 `dev`, 21 `labcoach-k3`, 2 tài khoản có hành vi kiểm thử hệ thống lặp lại trong file 05 (`HVEDABCD`, `HV669A20`). Giữ 53 tài khoản `(không ghi)` vì chưa đủ bằng chứng để kết luận là test/UAT. Còn **2.087** tài khoản.

| Dữ liệu | Trước lọc | Sau lọc | Thay đổi |
|---|---:|---:|---:|
| Người có dấu vết ở ít nhất một file sự kiện (theo thời điểm bắt đầu riêng của từng file) | 686 | 681 | -5 |
| Người có dấu vết video (04) | 594 | 590 | -4 |
| Người có chat (05) | 299 | 295 | -4 |
| Người có lời bạn học AI hiện ra (06) | 401 | 398 | -3 |
| Người có bản ghi Sổ (07) | 28 | 27 | -1 |

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Loại 5 `dev` + 21 `labcoach-k3` + 2 tài khoản có hành vi kiểm thử lặp lại; giữ 53 `(không ghi)` | 28 loại, còn 2.087 | Loại cả 53 `(không ghi)` | 81 loại, còn 2.034 | Nhóm không ghi tên không đủ chứng minh là tài khoản test. Chỉ loại khi có căn cứ từ nhóm lớp hoặc hành vi. |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ít nhất một dấu vết trong các file sự kiện trong cửa sổ chung 17–30/11 | 317/2.087 | Có dấu vết trong toàn bộ khoảng thời gian riêng của từng file (05 từ 16/09, 02 từ 25/09, 04 từ 06/10, 06 từ 07/10, 08 từ 17/11) | 681/2.087 | Cửa sổ chung tránh so sánh tính năng bằng các khoảng quan sát khác nhau. Phương án rộng có thêm 364 người nhưng không phải ai cũng có cơ hội được ghi nhận ở mọi tính năng. |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Một lượt = một cặp người × video; gộp hợp các đoạn đã phát, đoạn trùng chỉ tính một lần; hoàn thành nếu đạt ≥90% độ dài video | 1.965 cặp mở trong 17–30/11; 1.145 cặp có đủ dữ liệu đo; 815 cặp đạt ngưỡng (41,5% tổng cặp mở; 71,2% cặp đo được). 100/310 người xem có ít nhất một video hoàn thành (32,3%). | Một lượt = mỗi dòng `video_opened`; xem hết = có `video_ended` | 3.693 sự kiện mở; 788 cặp có `video_ended` (40,1% cặp mở); 104/310 người có `video_ended` (33,5%). | Một người mở lại cùng video nhiều lần không nên bị đếm thành nhiều người/lượt học độc lập. `video_ended` có thể xuất hiện khi tua tới cuối; phần trăm đoạn phát đã gộp trùng gần với lượng nội dung thực sự được phát hơn. |
| N4 | Ai là người dùng Sổ hiểu bài | Tính là dùng khi viết ít nhất một ý; mẫu số là người hoạt động từ ngày ra mắt 17/11 | 27/317 = 8,5%; 115/317 = 36,3% nếu chỉ tính mở tab | Mẫu số là toàn bộ tài khoản; hoặc chỉ cần mở tab là dùng | 27/2.087 = 1,3%; nếu tính mở tab: 115 người | Sổ ra mắt 17/11 nên không công bằng nếu chia cho người chưa có cơ hội dùng. Mở tab chưa chứng minh đã thực hiện hành vi học cốt lõi; viết ít nhất một ý là tiêu chí có giá trị hơn. |
| N5 | Thế nào là quay lại | Đếm ngày hoạt động khác nhau, không đếm số phiên; quay lại tuần kế tiếp nếu có ít nhất một ngày hoạt động trong tuần sau | Trong cửa sổ 17–30/11: 196/317 người hoạt động từ ≥2 ngày khác nhau (61,8%); retention tuần 17–22 sang 23–29 là 103/159 (64,8%). | Đếm số `session_started` từ 2 lần trở lên trong cùng cửa sổ | 128/317 = 40,4% | Nhiều phiên trong cùng ngày không đồng nghĩa người học quay lại vào ngày khác. Đếm ngày phản ánh nhịp học tốt hơn. |

**Lưu ý N2:** file 05 bắt đầu 16/09; file 02 bắt đầu 25/09; file 04 bắt đầu 06/10; file 06 bắt đầu 07/10; file 08 bắt đầu 17/11. Vì vậy không lấy số người có log toàn kỳ làm mẫu số chung cho so sánh tính năng. Cửa sổ 17–30/11 là phần giao nhau có dữ liệu của cả năm nguồn sự kiện.

**Lưu ý N3:** 6/130 video không có `do_dai_giay`. Trong cửa sổ chung có 1.965 cặp người × video mở; chỉ 1.145 cặp có đủ dữ liệu đoạn phát và độ dài để tính tỷ lệ. Vì vậy cần hiển thị cả tỷ lệ trên toàn bộ cặp mở (41,5%) và trên cặp đo được (71,2%), không giấu phần thiếu dữ liệu. Phép gộp đoạn trùng dùng hợp các khoảng thời gian, không cộng lặp các đoạn xem lại.

## Kiểm tay 10 cặp người × video (Bước 4)

**Hạt giống ngẫu nhiên:** `20261203`. Chọn ngẫu nhiên 10 cặp người × video có độ dài video và có dữ liệu đoạn phát; kiểm tra các dòng `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended`. Luật máy: hợp các đoạn phát, chia cho `do_dai_giay`, đạt ≥90% thì xem hoàn thành.

| # | Mã học viên | Video | % độ dài đã phát (đã gộp đoạn trùng) | Kết luận kiểm tay | Kết quả luật |
|---|---|---|---:|---|---|
| 1 | HV834062 | d01-r1-v02 | 7,0% | Chưa hoàn thành | Chưa hoàn thành |
| 2 | HV713F13 | d04-r3-v02 | 10,3% | Chưa hoàn thành; có nhiều lần flush `hidden` nhưng phần phát hợp lại vẫn ngắn | Chưa hoàn thành |
| 3 | HV54D5F1 | d09-r2-v04 | 100,0% | Hoàn thành | Hoàn thành |
| 4 | HV2FBEA3 | d09-r2-v05 | 100,0% | Hoàn thành; có hai lần mở nhưng chỉ tính một cặp người × video | Hoàn thành |
| 5 | HV9334A1 | d02-r2-v03 | 10,9% | Chưa hoàn thành | Chưa hoàn thành |
| 6 | HVC26545 | d01-r1-v03 | 5,8% | Chưa hoàn thành | Chưa hoàn thành |
| 7 | HV365409 | d10-r2-v04 | 100,0% | Hoàn thành | Hoàn thành |
| 8 | HVCDF030 | d03-r2-v01 | 25,2% | Chưa hoàn thành; có tua và nhiều flush `hidden`, không đủ 90% nội dung | Chưa hoàn thành |
| 9 | HVFAD227 | d07-r2-v01 | 24,7% | Chưa hoàn thành; mở lại nhiều lần nhưng phần đã phát hợp lại chưa đủ | Chưa hoàn thành |
| 10 | HV5F8DC3 | d04-v01-four-part-prompt | 5,0% | Chưa hoàn thành | Chưa hoàn thành |

**Kết quả rà soát sơ bộ theo các dòng log:** luật và kết luận trên khớp **10/10**. Trước khi nộp, Thảo cần tự mở 10 cặp này trong `04_video_events.csv` để xác nhận lại thao tác kiểm tay và ghi nhận các dòng log đã đọc; không xem bảng tính tự động là thay thế cho bước tự kiểm. Mẫu nhỏ này chỉ kiểm tra tính nhất quán trên 10 cặp, không chứng minh luật đúng cho toàn bộ dữ liệu. Các trường hợp dễ sai là mở lại video, đoạn phát trùng, tua tới cuối và flush do chuyển tab.

## Đối chiếu với AI (Bước 4)

> Phần dưới là câu trả lời ChatGPT dựa trên cùng dữ liệu đã lọc và các quy tắc N2–N3 được nêu trong tài liệu. Đây không phải một lượt chạy độc lập của công cụ AI khác; nếu nhóm dùng thêm một công cụ khác, cần thay bằng nguyên văn phản hồi thực tế của công cụ đó.

**Câu hỏi 1:** “Bao nhiêu % người học xem hết video?”

- **Câu trả lời của AI (ChatGPT):**

  > Trong cửa sổ 17–30/11/2026, có 310 người học đã mở ít nhất một video. Theo tiêu chí xem hết là phần đã phát sau khi gộp các đoạn trùng đạt ít nhất 90% độ dài video, có 100 người hoàn thành ít nhất một video. Tỷ lệ người học xem hết video là **100/310 = 32,3%**. Nếu tính theo cặp người × video, có 815/1.965 cặp mở đạt ngưỡng, tương đương **41,5%**. Chỉ 1.145/1.965 cặp có đủ dữ liệu đoạn phát và độ dài để đo, nên tỷ lệ trong nhóm đo được là **71,2%**. Các tỷ lệ này khác nhau do mẫu số khác nhau.

- **Số của nhóm:** 100/310 = **32,3% người học**; 815/1.965 = **41,5% cặp người × video**.
- **Đối chiếu:** khớp vì cùng tiêu chí N2–N3. Nếu AI chỉ đếm `video_ended`, kết quả là 104/310 = 33,5% người, nhưng tiêu chí đó có thể ghi nhận cả trường hợp tua tới cuối. Ưu tiên luật gộp đoạn phát vì đo nội dung được phát, không chỉ trạng thái kết thúc.

**Câu hỏi 2:** “Bao nhiêu % người học dùng trợ giảng AI?”

- **Câu trả lời của AI (ChatGPT):**

  > Trong cửa sổ 17–30/11/2026, có 317 người học hoạt động trên ít nhất một nguồn sự kiện. Có 82 người gửi ít nhất một câu hỏi `kieu=question` do chính người học viết trong `05_tutor_chat.csv`, sau khi loại các câu hỏi được app tự điền từ hai nút gợi ý. Vì vậy, tỷ lệ người học chủ động hỏi trợ giảng AI trong nhóm hoạt động là **82/317 = 25,9%**. Con số này không tính lời bạn học AI tự phát ra trong file 06 và không coi câu trả lời của AI là câu hỏi của người học.

- **Số của nhóm:** 82/317 = **25,9% người hoạt động**.
- **Đối chiếu:** khớp theo định nghĩa “chủ động hỏi Snoop”, loại câu tự điền. Nếu tính mọi người có bất kỳ tin chat nào trong file 05, mẫu số tử số sẽ khác; nếu tính cả lời bạn học AI ở file 06 thì không còn là metric riêng của hành vi hỏi trợ giảng Snoop.



## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** các script Python trong `dashboard/`. Chạy theo thứ tự ghi ở đầu `build_dashboard.py`. Bảng `partA_*.csv`, `partB_*.csv` chỉ chứa số tổng hợp.

**Kiểm chéo với metric của Thảo:** `dashboard/n3_video.py` tính lại luật N3 và ra đúng số của Thảo (1.965 cặp mở, 1.145 cặp đo được, 815 cặp đạt ngưỡng, 100/310 người). `dashboard/kpi_weekly.py` cũng ra đúng 317 người hoạt động, 82 người tự hỏi, 27 người viết sổ, 183/582 tin bấm nút, North Star 63 ngày học của 45 người. Retention khớp 103/159. **Activation chưa khớp:** theo luật mô tả ở metric 1, `kpi_compare.py` ra **166/580 = 28,6%**, còn bảng metric ghi 154/580. Vì vậy activation chưa đưa lên thẻ, chờ Thảo kiểm lại.

### A. Tổng quan (tối đa 6 thẻ)

Khung chung 17–30/11. Cột "So với" là tuần 17–22/11 → tuần 23–29/11, riêng retention so với kỳ trước.

| Thẻ | Con số | Định nghĩa | Mẫu số | So với | Output hay outcome |
|---|---|---|---|---|---|
| North Star: ngày học hoàn tất có tự xử lý | **63** (45 người) | Cặp người × ngày học có ≥1 video phát ≥90% **và** có tự hỏi / trả lời bạn học AI / viết sổ trong cùng ngày học | Đếm, không có mẫu số | 36 → 27 | Outcome proxy |
| Xem hoàn thành video | **32,3%** | Người có ≥1 video phát ≥90% độ dài (gộp đoạn trùng) | 100/310 người mở video | 42,4% → 21,9% | Outcome proxy |
| Quay lại tuần kế tiếp | **64,8%** | Hoạt động tuần 17–22/11 và có ≥1 ngày hoạt động tuần 23–29/11 | 103/159 người hoạt động tuần 17–22 | Kỳ trước (10–16 → 17–22/11): 37,1% (131/353) | Outcome hành vi |
| Tự hỏi trợ giảng Snoop | **25,9%** | Người có ≥1 câu hỏi tự gõ (**không tính tin bấm nút**; vẫn tính tin cộc lốc / ngoài bài vì nhãn chỉ có trên mẫu 300 tin) | 82/317 người hoạt động | 21,4% → 21,9% | Output |
| Viết Sổ hiểu bài | **8,5%** | Người viết ≥1 ý trong sổ (file 07) | 27/317 người hoạt động từ 17/11 | 5,0% → 6,9% | Output gần outcome |
| Canh chừng: tin AI do nút tự điền | **31,4%** | Tin khớp 2 câu mở đầu do app tự điền / tổng tin chat | 183/582 tin | 29,8% → 31,5% | Guardrail |

Tử số và mẫu số của mỗi thẻ cùng nhóm người (đã lọc N1) và cùng khoảng thời gian. Hai tuần không cộng lại bằng cả khung vì cả khung có thêm ngày 30/11, và một người có thể hoạt động ở cả hai tuần.

### B. Theo tính năng
Script: [dashboard/build_partB.py](dashboard/build_partB.py). Bảng tổng hợp `dashboard/partB_*.csv` chỉ chứa số, không có chữ người học. Đã lọc 28 tài khoản theo `work/clean/excluded_accounts.csv` (N1); script tự đọc file này.

- **Video: người học bỏ dở ở đâu?** ![](dashboard/partB_video_bo_do.png)
  - Một cặp người × video "còn xem tới mốc x%" khi điểm x% nằm trong hợp các đoạn đã phát. Tua qua thì không tính là đã xem. Mẫu số là 1.145 cặp đo được (khung 17–30/11).
  - **Tụt mạnh nhất ở đầu video:** từ 96% ở mốc 0% còn 87% ở mốc 10%; riêng mốc 1% → 2% mất 4,9 điểm. Sau đó giảm đều và chậm: 79% ở giữa video, 74% ở mốc 90%, 69% xem tới cuối.
  - **Chưa thấy trong biểu đồ:** 820/1.965 cặp mở video (42%) không đo được, vì không có đoạn phát nào hoặc video không có độ dài. Phần lớn là mở rồi rời đi ngay, nên tỷ lệ bỏ ở đầu video thực tế còn cao hơn.
- **Trợ giảng AI: người học hỏi ở đoạn nào?** ![](dashboard/partB_ai_vi_tri.png)
  - **Khoảng thời gian: toàn kỳ 16/09–30/11** (2.049 tin của 295 người), không dùng khung chung 17–30/11 của N2. Biểu đồ này hỏi "người học vướng ở đâu trong bài", cần đủ chấm; khung 17–30/11 chỉ có 582 tin. Tỷ lệ tin bấm nút trên dashboard dùng **31,4% (183/582, khung 17–30/11)** ở metric 8, không dùng số toàn kỳ. Biểu đồ vẫn tách tin bấm nút (màu cam) theo cùng hai câu mở đầu như metric 8.
  - Có 1.340 tin hỏi dưới video ghi được vị trí. Tin dồn vào **giây 150–210** của bài: 31,6% số tin. Riêng tin bấm nút còn dồn hơn: 46,7% nằm ở khúc này. Có thể đây là chỗ slide có câu gợi ý để bôi đen.
  - **19,5% tin gửi ở giây 0–30**, gần như toàn bộ là tin tự gõ (254/261): hỏi trước khi xem hoặc lúc video chưa phát. Nhãn Chặng 3 trên mẫu: 38 tin ở giây 0–30 có 24 tin `tu_hoi` (đa số nhãn B `hieu_khai_niem`) và 12 tin cộc lốc / ngoài bài. Phần lớn là hỏi khái niệm trước khi xem, không chỉ là chào hỏi; mẫu nhỏ nên chỉ đọc là xu hướng.
  - Số tin giảm mạnh theo ngày học: ngày 1 có 497 tin (100 người), ngày 4 có 485 tin, từ ngày 10 trở đi dưới 65 tin mỗi ngày.
- **Trợ giảng AI: người học gửi loại tin gì?** ![](dashboard/partB_ai_nhan.png)
  - **Mẫu số: 300 tin** (mẫu ngẫu nhiên của Thịnh từ 2.049 tin đã lọc, **16/09–30/11**), không phải 317 người. Script: [dashboard/build_partB_nhan.py](dashboard/build_partB_nhan.py).
  - **Đã áp lại luật 1 bằng code:** 64/300 tin khớp hai câu mở đầu do nút tự điền (21,3%; toàn kỳ là 526/2.049 = 25,7%), nhưng model v1 chỉ gắn `bam_nut` cho 38 tin; 21 tin bị gắn `hoi_sau`, 5 tin bị gắn `tu_hoi`. Sau khi sửa: `hoi_sau` từ 52 còn 31 tin, `bam_nut` từ 43 lên 69 tin. `labels.csv` giữ nguyên, bảng `partB_ai_nhan.csv` có cả cột nhãn gốc.
  - **Tự xử lý (tự hỏi, hỏi sâu, nêu ý) 56,0%** (168/300 tin), **theo khuôn (bấm nút, đáp ngắn) 26,7%**, **không để học (cộc lốc, ngoài bài) 17,3%**. Chỉ **20,3%** là hỏi sâu hoặc nêu ý riêng.
  - **Độ tin:** model khớp nhãn chốt 21/30 tin (70,0%); model không gắn `dap_ngan` lần nào, cả 3 tin `dap_ngan` chốt đều bị đẩy lên `hoi_sau` / `neu_y_rieng`. Vì vậy 56,0% có thể vẫn cao hơn thực tế.
  - **Thẻ "Tự hỏi trợ giảng Snoop" ở phần A** đã bỏ tin bấm nút, nhưng **vẫn tính tin cộc lốc và ngoài bài** (nhãn chỉ có trên mẫu, không có cho mọi tin). Đọc 25,9% là mức trên.
- **Sổ hiểu bài, từ ngày ra mắt 17/11:** ![](dashboard/partB_so_hieu_bai.png)
  - Phễu cả giai đoạn: **115 người mở sổ → 27 người viết và được Snoop nhận xét (23,5% số người mở) → 17 người nhờ nhận xét từ 2 lần trở lên (63% số người viết)**. Bước 2 và 3 đếm từ file 07 (`so_lan_nho_nhan_xet`), khớp N4 (27 người).
  - **Dấu vết lệch:** 2 trong 27 người có bản viết ở file 07 nhưng file 08 không ghi `so_hieu_bai_reviewed`. Đếm theo file 08 chỉ ra 25 người viết và 15 người viết lại, nên đường theo ngày (lấy từ 08) hơi thấp hơn phễu.
  - Ngày 27/11 vọt lên 45 người mở sổ, các ngày khác 4–11 người. Cùng ngày đó số người vào app cũng tăng (69 người). Có thể do lớp nhắc dùng sổ; data không ghi lý do.
  - Mẫu số của phễu là số người mở sổ. Tỷ lệ "dùng sổ" trên người hoạt động từ 17/11 là **27/317 = 8,5%** (N4).

### C. Phân nhóm người dùng

![](dashboard/partC_nhom.png)

Nhóm lấy từ `work/clean/segments.csv` (Thảo, định nghĩa ở [4-segments.md](4-segments.md)), 317 người hoạt động 17–30/11. Script: [dashboard/build_partC.py](dashboard/build_partC.py), bảng số `dashboard/partC_nhom.csv`. Định nghĩa nhóm đã dùng số ngày, tin tự viết, trả lời bạn học AI và ý sổ, nên dashboard so sánh bằng **chỉ số nằm ngoài định nghĩa** để tránh vòng lặp.

| Nhóm | Số người (% / 317) | Xem hết ≥1 video (N3) | Có ≥1 tin bấm nút | Tin trong mẫu nhãn (người) | Tin tự xử lý / theo khuôn |
|---|---|---|---|---|---|
| Ghé qua | 121 (38,2%) | 10,7% | 5,8% | 35 (19) | 54,3% / 31,4% |
| Học đều | 167 (52,7%) | 38,9% | 16,2% | 97 (38) | 47,4% / 44,3% |
| Học chủ động | 29 (9,1%) | **75,9%** | 27,6% | 72 (26) | **68,1%** / 26,4% |

- **Học chủ động xem hết video gấp đôi Học đều (75,9% so với 38,9%)**, dù xem video không nằm trong định nghĩa nhóm. Ở 29 người này, xem bài và tự xử lý đi cùng nhau.
- **Học đều là nhóm đông nhất, và gần một nửa tin AI của họ là theo khuôn (44,3%)**: họ có hỏi, nhưng chủ yếu bằng nút tự điền.
- **Giới hạn:** cột nhãn là tin của các nhóm **nằm trong mẫu 300 tin (16/09–30/11)**, nên có cả tin trước 17/11; mỗi nhóm chỉ 35–97 tin, Ghé qua chỉ 19 người. Đọc là xu hướng, chưa phải tỷ lệ chính xác.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Tỷ lệ xem hoàn thành giảm gần một nửa, từ 42,4% (64/151) tuần 17–22 xuống 21,9% (53/242) tuần 23–29.** Tuần 23–29 có 142 người mở video mà tuần trước không hoạt động; nhóm này chỉ 14,1% xem hoàn thành ≥1 video, và chủ yếu mở video ngày học 1. Người quay lại cũng giảm, nhưng ít hơn: còn 33,0% | Đợt người mới vào muộn (khớp với "đuôi học bù" ở Chặng 1): mở bài đầu để xem thử chứ chưa học thật. Người cũ đang học tới ngày 13–14, nội dung mới hơn và có thể khó hơn | Theo dõi tỷ lệ xem hoàn thành **tách theo người mới / người quay lại**, đừng gộp chung. Kiểm xem nhóm mới có lịch lớp khác không (data không có lịch lớp) |
| 2 | **Bỏ dở dồn vào 10% đầu video:** số cặp còn xem tụt từ 96% xuống 87%, sau đó mỗi 10% độ dài chỉ mất khoảng 1–3 điểm. Thêm 42% cặp mở video không có đoạn phát nào đo được | Người học mở để xem bài này nói gì rồi chuyển đi, hoặc vào nhầm bài. Đã qua được phần mở đầu thì thường xem gần hết | Kiểm phần mở đầu của các video có tỷ lệ bỏ ở 10% đầu cao nhất. Thử đưa câu hỏi mở đầu và mục tiêu bài lên sớm hơn. Cần sự kiện ghi người học rời trang khi chưa phát gì |
| 3 | **Giả thuyết 2 của Thảo chưa được ủng hộ:** trong 159 người hoạt động tuần 17–22, người có tự hỏi Snoop quay lại tuần sau 55,9% (19/34), người không tự hỏi quay lại 67,2% (84/125). **Giả thuyết 3 chưa đủ data:** chỉ 8 người viết sổ trong tuần 17–22, có 4 người quay lại (50,0%), so với 61,3% (19/31) ở nhóm chỉ mở sổ | Người tự hỏi có thể là người đang vướng hoặc chỉ ghé hỏi một lần. Retention đo "có quay lại", không đo "hiểu bài". Mẫu 34 người và 8 người còn quá nhỏ | Kiểm lại giả thuyết 2 với nhãn Chặng 3: tách `tu_hoi` / `hoi_sau` khỏi `coc_loc`. Thêm vài tuần data rồi kiểm lại giả thuyết 3. Chưa đủ căn cứ để đầu tư theo hướng "đẩy người học hỏi AI nhiều hơn" |

**Giả thuyết ở Bước 1:** giả thuyết 1 **được ủng hộ**: trong 417 cặp người × ngày học có phát video (17–30/11, 198 người), ngày có ≥1 video xem hết có tự xử lý trong cùng ngày học **28,6% (63/220)**, ngày có phát nhưng chưa xem hết chỉ **20,3% (40/197)**. Xét riêng 49 người có cả hai loại ngày: 32,6% so với 7,0%. Đây là tương quan, chưa chứng minh xem hết *gây ra* tự xử lý. Giả thuyết 2 **chưa được ủng hộ** (55,9% so với 67,2%, n = 34 / 125); giả thuyết 3 **chưa đủ data** (n = 8).
