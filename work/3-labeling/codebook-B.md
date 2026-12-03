# Bộ nhãn B · Người học cần gì khi nhắn AI

## Cách lấy mẫu

Đã dùng `work/clean/excluded_accounts.csv` từ commit `1b79543` để lọc `data/05_tutor_chat.csv`. Danh sách chung có 28 mã tài khoản hợp lệ và không trùng. Loại 164 tin trong 2.213 tin, còn 2.049 tin với mã `ma_tin` duy nhất.

Đã lấy 50 tin không hoàn lại bằng `random.Random(20261203).sample(sorted(ma_tin_da_loc), 50)`. Qwen3-4B-Instruct-2507 Q4_K_M chạy cục bộ đã đọc và gắn nhãn thử cho đủ 50 tin. Dùng kết quả thử để chọn ví dụ và điều chỉnh ranh giới nhãn.

Chạy từ gốc repo để kiểm tra danh sách mã mà không xuất nội dung hội thoại:

```powershell
python work/3-labeling/prepare_input.py codebook --excluded-ref 1b79543 --ids-only
```

## Bộ nhãn

Giữ 7 nhãn. Lượt thử không có tin thuộc nhãn ứng viên `dinh_huong_hoc`, nên nhóm câu hỏi về lộ trình của khóa vào `van_hanh_lop`. Mỗi tin có một nhãn theo nhu cầu chính trong lời nhắn. Nếu có nhiều yêu cầu, chọn yêu cầu cụ thể mà người học muốn AI giải quyết ngay.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn biết khái niệm, cơ chế, sự khác biệt hoặc cần ví dụ để hiểu kiến thức. | `T00254` | `T00878` | Với `hieu_doan_bai`, chọn nhãn này khi kiến thức cần hỏi đã rõ ngay trong câu. |
| `hieu_doan_bai` | Muốn AI diễn giải một đoạn slide, đoạn giảng hoặc câu nói đang tham chiếu. | `T01273` | `T01430` | Với `hieu_khai_niem`, trọng tâm là đoạn được trích hoặc được trỏ tới. |
| `lam_bai` | Muốn làm, kiểm tra hoặc hiểu đáp án của câu hỏi, bài tập hay mini lab. | `T01971` | `T01193` | Với `ap_dung_thuc_te`, bài làm có sẵn trong khóa học được ưu tiên ở đây. |
| `ap_dung_thuc_te` | Muốn chọn cách dùng, triển khai hoặc sửa lỗi trong tình huống ngoài bài tập của khóa. | `T00676` | `T00778` | Với `hieu_khai_niem`, nhãn này cần một tình huống triển khai hoặc quyết định cụ thể. |
| `van_hanh_lop` | Muốn biết lịch, hạn nộp, quyền truy cập, cách thao tác trên hệ thống hoặc nên học nội dung nào tiếp theo trong khóa. | `T00421` | `T00355` | Với `lam_bai`, chọn nhãn này nếu vướng thủ tục nộp, truy cập hoặc tìm bài học. |
| `tuong_tac_ngoai_hoc` | Muốn trò chuyện xã hội với AI hoặc thử vai trò, phản hồi, giới hạn của hệ thống. | `T01652` | `T00016` | Với `khac`, chỉ dùng khi ý định giao tiếp hoặc thử hệ thống nhận diện được. |
| `khac` | Chưa xác định được nhu cầu từ tin và ngữ cảnh được cung cấp. | `T01420` | `T00215` | Với `tuong_tac_ngoai_hoc`, chọn `khac` khi tin quá mơ hồ, lỗi gõ hoặc chỉ xác nhận rời. |

**Nhãn “khác” trên mẫu 50 tin:** 4/50 (8%). Đây là kết quả đọc thử của model cục bộ.

| Nhãn | Số tin trong lượt thử |
|---|---:|
| `hieu_khai_niem` | 15 |
| `hieu_doan_bai` | 13 |
| `ap_dung_thuc_te` | 8 |
| `lam_bai` | 4 |
| `khac` | 4 |
| `tuong_tac_ngoai_hoc` | 3 |
| `van_hanh_lop` | 3 |
