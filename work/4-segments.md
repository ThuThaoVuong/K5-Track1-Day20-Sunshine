# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | `so_ngay_hoat_dong` = 1 | 121 | 38,2% |
| Học đều | `so_ngay_hoat_dong` ≥ 2 **và** tin tự viết < 5 **và** trả lời bạn học AI = 0 **và** ý sổ < 2 | 167 | 52,7% |
| Học chủ động | `so_ngay_hoat_dong` ≥ 2 **và** (tin tự viết ≥ 5 **hoặc** trả lời bạn học AI ≥ 1 **hoặc** ý sổ ≥ 2) | 29 | 9,1% |

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: đối chiếu 29 mã thuộc nhóm Học chủ động với `work/clean/excluded_accounts.csv` (28 tài khoản dev / labcoach / hành vi bất thường). **Kết quả: không có mã nào trùng.** Tất cả 4 pro user chọn đều có `nhom_lop = AI20K Level 3-4`.

**4 pro user**. Script: [clean/chon_pro_user.py](clean/chon_pro_user.py), danh sách: [clean/pro_users.csv](clean/pro_users.csv). Luật: trong 29 người Học chủ động, lấy người (1) đạt ≥2/3 tiêu chí chủ động, (2) tin bấm nút ít hơn tin tự viết, (3) phần video phát lúc tab ẩn ≤30% (trung bình mọi người 14%); rồi xếp theo số ngày hoạt động, lấy 4.

| Pro user | Mã | Ngày hoạt động | Video xem hết | Tin tự viết / bấm nút | Trả lời bạn học AI | Ý sổ | Người đọc |
|---|---|---|---|---|---|---|---|
| 1 | HV66CBDC | 6 | 24 | 14 / 0 | 1 | 3 | Nguyễn Ánh Dương |
| 2 | HVE1F2C5 | 6 | 5 | 8 / 0 | 3 | 0 | Nguyễn Ánh Dương |
| 3 | HV8B9262 | 5 | 2 | 13 / 0 | 8 | 0 | Đinh Lê Thịnh |
| 4 | HV368544 | 3 | 2 | 7 / 2 | 1 | 0 | Đinh Lê Thịnh |

Số đếm trong khung 17–30/11. Bị loại dù đạt ≥2 tiêu chí: HVDEC27B (56% thời lượng phát lúc tab ẩn), HV470EA3 (6 tin bấm nút, 5 tin tự viết). Đáng chú ý ở chiều ngược lại: HVFE6ABE nhiều ngày nhất nhóm (8 ngày, 34 video, 16 ý sổ) nhưng 16 tin bấm nút so với 3 tin tự viết, nên chỉ đạt 1 tiêu chí.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết N3 – trung bình) | Trợ giảng AI (tin tự viết / trả lời bạn học AI – trung bình) | Sổ hiểu bài (ý viết – trung bình) |
|---|---|---|---|
| Ghé qua | 0,31 | 0,84 tin tự viết · 0,01 trả lời | 0,18 |
| Học đều | 3,48 | 0,37 tin tự viết · 0,00 trả lời | 0,04 |
| Học chủ động | **6,79** | **8,14** tin tự viết · **0,66** trả lời | **2,21** |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV66CBDC (pro user 1) | **Theo đợt, về đêm.** 6 ngày (18–27/11), chỉ máy tính, 89% dấu vết rơi vào 19h–2h. Riêng tối thứ Sáu 20/11 (20h16 → 0h17) mở liền 34 video từ ngày học 1 tới 9, theo thứ tự: học bù cả tuần trong một đêm. 24 video đạt N3; phát lúc tab ẩn 28% số lần gửi | Hỏi định nghĩa ("eval là chỉ số gì" `T01752`, "ticket là gì" `T01763`), phần lớn ở 3,5 phút đầu video. Ngày học 9 gửi dồn 8 tin trong 6 phút (23h53–23h58, `T01753`–`T01760`), xoay quanh trace và eval harness. Viết 3 ý vào sổ cùng tối 20/11, mỗi ý nhờ nhận xét 1 lần, không sửa lại dù Snoop chỉ ra chỗ thiếu | 14 tin: `tu_hoi` 5 · `bam_nut` 4 (nghi chép: 4 câu viết chuẩn, gửi trong 1 phút cùng một vị trí, khác hẳn cách gõ thường ngày, `T01753`–`T01756`; Snoop báo ý nằm trong ghi chú slide) · `hoi_sau` 2 · `neu_y_rieng` 2 · `coc_loc` 1 | **Học nhiều, hỏi chưa sâu.** Xem hết nhiều video nhất trong 4 người, nhưng chỉ 4/14 tin là hỏi sâu / nêu ý. Có một lần nêu ý thật: so sánh eval harness với agent harness (`T01758`), Snoop sửa lại cho đúng. Theo luật nhóm thì 14 tin tự viết, nhưng 4 tin nghi chép câu gợi ý: số đếm làm người này trông chủ động hơn thực tế | **Để hiểu**: hỏi khái niệm, xin giải thích "hiểu đơn giản" (`T01760`). Không xin đáp án bài tập, không phản biện AI | 4/5 đạt. Đúng và rõ: `T01750`, `T01752`, `T01758` (sửa đúng chỗ hiểu sai), `T01760`. **Từ chối nhầm** `T01763`: bảo "ticket" ngoài phạm vi bài, câu sau (`T01764`) lại trả lời và trỏ đúng Phần 1 của bài | Nguyễn Ánh Dương |
| HVE1F2C5 (pro user 2) | **Đều, ban ngày, mỗi lần một ngày học.** 12 ngày (9–30/11; 6 ngày trong 17–30/11), 59% dấu vết lúc 9h–13h và 25% lúc 17h–18h, ngày thường. Dùng điện thoại 6 phiên, máy tính 4, máy tính bảng 1. Học trọn từng ngày học: ngày 4 vào 10/11, ngày 3 vào 11/11, ngày 5 rải 12–20/11; hầu hết video đạt ≥96%. Ít tua tới (16/64 lần tua). Mở sổ 3 lần, không viết | Hỏi về prompt, agent, nén ngữ cảnh; nhiều nhất ở ngày học 4. Hay tranh luận với bạn học AI Ducky và Naveen: phản bác Ducky về nén ngữ cảnh 3 lượt liền (`T00898`–`T00900`). Khi bị bạn học AI hỏi vặn thì quay sang nhờ Snoop trả lời hộ ("nhờ thầy trả lời nhé" `T00901`, `T01141`) | 34 tin: `hoi_sau` 10 · `dap_ngan` 9 · `tu_hoi` 7 · `neu_y_rieng` 5 · `bam_nut` 3 | **Sâu thật một phần.** 15/34 tin là hỏi sâu / nêu ý: góp ý prompt có lý do và ví dụ (`T00846`, `T00847`), so sánh hoàn phí với tra đơn (`T01730`). Nhưng 9 tin là trả lời ngắn, đoán đáp án không lý do (`T00892`, `T01142`). 7 trong 10 tin `hoi_sau` chỉ là "tôi không hiểu", "giải thích đi", "cho ví dụ" (`T01726`–`T01728`) hoặc nhờ Snoop trả lời hộ | **Cả hai.** Khi hứng thú thì tự nêu ý, phản biện bạn học AI. Khi bí câu hỏi thì nhờ Snoop trả lời hộ, hoặc nhắn ngắn đòi giải thích lại thay vì tự nghĩ | 3/5 đạt. Đúng và rõ: `T00846` (góp ý cụ thể phần còn thiếu), `T00885` (đủ ví dụ few-shot đúng và sai), `T01730`. **Từ chối nhầm** `T00976`: bảo capabilities "bài hôm nay chưa nói tới", trong khi đây là một trong năm phần system prompt của ngày học 4. **Không trả lời đúng điều hỏi** `T01725`: xin ví dụ lọc kết quả công cụ, AI chỉ nhắc lại đáp án A rồi hỏi ngược; bị hỏi thêm 3 lần (`T01726`–`T01728`) vẫn không đưa ví dụ | Nguyễn Ánh Dương |
| HV8B9262 (pro user 3) | Có dấu vết ở 7 ngày trong toàn kỳ, 5 ngày trong 17–30/11. Xem vào cả buổi sáng và buổi tối. Có 2 video đạt N3 trong cửa sổ nhóm. Mở Sổ 3 lần trên 25–26/11, chưa có bản viết ở file 07. | 13/15 tin thuộc ngày học 15, trong đó 8 tin trả lời bạn học AI. Các câu có mốc gửi ở khoảng giây 35–191 trong ngày học này. Vừa hỏi Snoop (`T01889`, `T01890`), vừa trả lời Ducky và Naveen (`T01891`, `T01893`, `T01899`). | 15 tin: `neu_y_rieng` 7 · `hoi_sau` 3 · `tu_hoi` 3 · `dap_ngan` 2. | V2 ghi nhận 10/15 tin hỏi sâu hoặc nêu ý riêng. Trong 9 lượt trả lời bạn học AI, 6 lượt được gắn `neu_y_rieng`, gồm `T01899` và `T01900`. Dấu hiệu rõ nhất nằm ở lượt đối đáp. | Có cả tự lập luận (`T01899`, `T01900`) lẫn tìm trợ giúp để giải bài (`T01889`, `T01890`). | **5/5 đạt theo rà sơ bộ bằng model cục bộ**: `T00959`, `T00960`, `T01892`, `T01894`, `T01901`. Mẫu chỉ đánh giá câu trả lời đúng trọng tâm và rõ ở năm lượt, chưa đo mức hiểu của người học. | Đinh Lê Thịnh |
| HV368544 (pro user 4) | Có dấu vết ở 4 ngày toàn kỳ, 3 ngày trong 17–30/11. Phần lớn dấu vết video trong khung 6h–12h. Có 2 video đạt N3 trong cửa sổ nhóm. Mở Sổ 1 lần ngày 21/11, chưa có bản viết ở file 07. | Cả 9 tin dồn vào ngày 21/11, ngày học 13: 8 câu hỏi Snoop và 1 phản hồi Ducky (`T01766`). Có 3 tin chung vị trí giây 114,8 (`T01768`–`T01770`). | 9 tin: `coc_loc` 2 · `bam_nut` 2 · `tu_hoi` 2 · `hoi_sau` 2 · `neu_y_rieng` 1. | V2 ghi nhận 3/9 tin hỏi sâu hoặc nêu ý riêng (`T01766`, `T01767`, `T01769`). Có dấu hiệu đào sâu xen với tin bấm nút và tin ngắn. | Chủ yếu hỏi Snoop. `T01767` và `T01769` được đọc là muốn hiểu thêm, còn `T01766` là phản hồi có ý riêng theo v2. | **4/5 đạt theo rà sơ bộ bằng model cục bộ**: `T01765`, `T01766`, `T01767`, `T01773`. `T01772` bị chấm thiếu rõ. Chưa xác nhận trường hợp từ chối nhầm. | Đinh Lê Thịnh |

**Ghi chú chân dung 1, 2 (Dương):** đọc toàn bộ log 02, 04, 05, 06, 07, 08 của hai người, cả kỳ chứ không chỉ 17–30/11. Pro user 2 có 26/34 tin trước 17/11, nên số đếm của nhóm (17–30/11) thấp hơn mức dùng thật. Nhãn A gắn khi đọc theo 11 luật của bộ nhãn A, để Thịnh đối chiếu với nhãn model. Trích dẫn dưới 20 chữ, dẫn bằng mã tin.

**Ghi chú chân dung 3, 4 (Thịnh).** Đọc log toàn kỳ. [`pro-user-labels.csv`](3-labeling/pro-user-labels.csv) lưu kết quả v2 cho cả **72 tin của 4 người**, gồm 14, 34, 15 và 9 tin. Các nhãn trong chân dung 1, 2 là nhãn đọc tay của Dương, có thể lệch với CSV model. Năm câu trả lời của mỗi pro user 3, 4 được lấy ngẫu nhiên từ các tin có phản hồi, hạt giống `20261204`; chấm sơ bộ cục bộ theo trọng tâm, độ rõ và dấu hiệu từ chối nhầm. Thịnh cần tự kiểm lại 10 câu trước khi nộp.

## So với số đông

Trong 17–30/11, nhóm **Học chủ động** có trung bình **6,79 video đạt N3, 8,14 tin tự viết và 2,21 ý Sổ/người** (29 người). Gộp hai nhóm còn lại từ `segments.csv` cho **2,15 video, 0,57 tin và 0,10 ý/người** (288 người). Tin tự viết và ý Sổ đã tham gia định nghĩa nhóm, nên chênh lệch video là quan sát độc lập hơn. Hai chân dung 3, 4 có phản hồi qua lại với AI nhưng chưa viết Sổ, cho thấy người học có thể chủ động dưới những hình thức khác nhau.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Lượt trả lời bạn học AI có thể tạo cơ hội để người học nêu ý riêng.** V2 gắn `neu_y_rieng` cho 6/9 lượt trả lời của pro user 3 (ví dụ `T01899`) và 1/1 lượt trả lời của pro user 4 (`T01766`). Đây là hành vi có thể khuyến khích bằng câu hỏi mời người học giải thích lý do. Mẫu hai người chưa đủ để kết luận về hiệu quả của tính năng.
2. **Nhiều tin có thể tập trung trong một đoạn rất ngắn.** Pro user 3 gửi `T01889` và `T01890` ở khoảng giây 35 và 65 trong ngày học 15. Pro user 4 gửi `T01768`–`T01770` tại cùng vị trí giây 114,8 trong ngày học 13. Cụm tin cho biết nơi nên kiểm tra nội dung và câu trả lời của AI, nhưng tự nó chưa cho biết người học đã hiểu sau đó hay chưa.

**Đề xuất cho sản phẩm:** Thử một câu hỏi gợi người học tự giải thích bằng một câu sau lượt hỏi đáp với AI, có thể lưu vào Sổ. Theo dõi tỷ lệ tự giải thích thành công thay vì số tin phát sinh.

**Sự kiện còn thiếu:** Kết quả của câu kiểm tra hiểu ngắn sau lượt hỏi AI, gắn với `ma_tin` và `ngay_hoc`. Ghi người học có trả lời và trả lời đúng hay không để phân biệt hỏi thêm vì đã hiểu và hỏi lại vì vẫn còn vướng.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ.** Preclass mới giúp một nhóm nhỏ học trọn một ngày học trước buổi lớp, còn trợ giảng AI chưa cho thấy giúp hiểu bài hơn, nên chưa nên đầu tư theo hướng tăng số tin nhắn.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **45 người (14,2%)** có ít nhất 1 ngày học hoàn tất, tổng **63 ngày học** (North Star) | Cặp người × ngày học có ≥1 video phát ≥90% độ dài (gộp đoạn trùng) **và** tự hỏi AI / trả lời bạn học AI / viết sổ trong cùng ngày học | 317 người hoạt động 17–30/11, đã lọc 28 tài khoản |
| **32,3%** người mở video xem hết ≥1 video, và đang giảm: **42,4% → 21,9%** từ tuần 17–22 sang tuần 23–29 | Người có ≥1 video phát ≥90% độ dài (gộp đoạn trùng) | 100/310 người mở video 17–30/11 (tuần: 64/151 và 53/242) |
| Chỉ **20,3%** tin gửi AI là hỏi sâu hoặc nêu ý riêng; **26,7%** là theo khuôn (bấm nút tự điền, trả lời ngắn) | Nhãn A (bộ 7 nhãn ICAP rút gọn) do model gắn, khớp nhãn tay 21/30; tin khớp câu nút tự điền luôn tính là bấm nút | 300 tin lấy ngẫu nhiên từ 2.049 tin đã lọc, 16/09–30/11 |

**Thêm từ phân nhóm và pro user.**
- **Video và tự xử lý đi cùng nhau.** Nhóm Học chủ động (29 người, 9,1%) xem hết ≥1 video **75,9%**, so với **38,9%** ở nhóm Học đều, dù xem video không nằm trong định nghĩa nhóm. Ngày học có video xem hết thì có tự xử lý trong cùng ngày **28,6%**, so với **20,3%** ở ngày chưa xem hết (giả thuyết 1).
- **Nhắn nhiều chưa phải hỏi sâu.** Người tự hỏi Snoop quay lại tuần sau **55,9%** (19/34), thấp hơn người không hỏi (**67,2%**, 84/125). Hai pro user đọc kỹ có 7/10 câu trả lời của AI đạt; 3 câu hỏng là AI từ chối nhầm nội dung có trong bài (`T01763`, `T00976`) hoặc 4 lần không đưa được ví dụ khi người học xin (`T01725`–`T01728`).

**Một đề xuất cho đội sản phẩm:** đầu tư AI theo **chất lượng câu trả lời và việc người học tự giải thích**, không theo số tin. Cụ thể:
- sửa lỗi từ chối nhầm, bằng cách cho Snoop đọc đủ nội dung cả ngày học, không chỉ đoạn đang xem;
- sau mỗi lượt hỏi đáp, gợi ý người học viết lại ý vừa hỏi vào Sổ hiểu bài.

Thước đo thành công là North Star (ngày học có video xem hết **và** có tự xử lý), không phải số tin AI.

**Một điều tracking còn thiếu:** **kết quả câu hỏi bật lên giữa video** (người học chọn đáp án nào, đúng hay sai). Đây là dấu vết gần nhất với "hiểu bài", nhưng file 04 chỉ ghi việc tua qua câu hỏi (`tua_qua_cau_hoi`), không ghi câu trả lời. Có dữ liệu này mới so được người dùng AI có trả lời đúng nhiều hơn người không dùng hay không.
