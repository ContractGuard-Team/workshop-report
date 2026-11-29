---
title: "Kiểm thử trên web"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.4.2. </b> "
---

Kiểm thử như người dùng thật trên trình duyệt, với model thật phía sau.

1. Mở `APP_URL` → **Đăng ký** bằng địa chỉ `TEST_EMAIL` (mục 5.2.3) → mở email xác minh → đăng nhập. Thử thêm nút
   **Đăng nhập bằng Google** với tài khoản đã thêm vào *Test users*.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép: form **Đăng ký**, email xác minh nhận được từ SES, và trang danh sách hợp đồng sau khi đăng nhập.
{{% /notice %}}

![Đăng ký và xác minh email](/images/5-Workshop/web/web-register-verify.png)

2. **Hợp đồng → Tải hợp đồng mới**, chọn `contracts/examples/sample-contract.pdf` trong repository web (hợp đồng mẫu,
   không có dữ liệu thật).

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trang **Tải hợp đồng mới** đã chọn `sample-contract.pdf`, và hộp thoại **Khai báo ngữ cảnh hợp đồng**.
{{% /notice %}}

![Upload hợp đồng mẫu](/images/5-Workshop/web/web-upload-dialog.png)

3. Điền hộp thoại **Khai báo ngữ cảnh hợp đồng** rồi xác nhận: trang *Đang phân tích hợp đồng* hiện lần lượt các bước khi worker gửi `progress`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trang *Đang phân tích hợp đồng* với các bước đang chạy (có thể ghép thêm log EC2 cùng thời điểm).
{{% /notice %}}

![Tiến độ phân tích](/images/5-Workshop/model/e2e-progress.png)

4. Khi xong, trang kết quả hiện phân tích thật: điểm rủi ro tổng, rủi ro theo mức kèm trích dẫn nguyên văn và căn cứ pháp luật, đề xuất sửa; bấm một rủi ro → **Xem trong văn bản** nhảy tới điều khoản.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trang kết quả của hợp đồng vừa phân tích bằng model thật: điểm rủi ro, một rủi ro đang mở với trích dẫn và căn cứ pháp luật, đề xuất sửa.
{{% /notice %}}

![Kết quả phân tích](/images/5-Workshop/model/e2e-result.png)

5. Tab **Checklist** có 20 mục CY/PR/TP; **Xuất báo cáo** tải được PDF và DOCX.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Tab **Checklist** và file báo cáo PDF vừa tải mở trên máy.
{{% /notice %}}

![Checklist và báo cáo](/images/5-Workshop/web/web-report-export.png)

6. Hỏi chatbot một câu về hợp đồng (ví dụ "Bên cung cấp có được giữ dữ liệu khách hàng sau khi chấm dứt hợp đồng không?"): Agent 3 trả lời trong 3 phút, kèm nút trích dẫn điều khoản.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Khung chat: câu hỏi, câu trả lời của trợ lý AI và nút trích dẫn điều khoản.
{{% /notice %}}

![Chatbot](/images/5-Workshop/model/e2e-chat.png)

7. Phân tích lại hợp đồng và bấm **Hủy** khi đang chạy: worker dừng trong vài giây, trang hiện trạng thái đã hủy.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trang hợp đồng sau khi bấm **Hủy** (trạng thái đã hủy).
{{% /notice %}}

![Hủy phân tích](/images/5-Workshop/model/e2e-cancel.png)

#### Kịch bản lỗi trên web

| Kịch bản trên web | Cách tạo | Kỳ vọng | Kết quả thực tế |
| --- | --- | --- | --- |
| File sai định dạng | Upload một file `.txt` hoặc PDF > 20 MB | Giao diện từ chối, không có object mới trong `quarantine/` | [điền] |
| Model tắt | Trên EC2 chạy `docker compose stop worker`, rồi phân tích một hợp đồng | Sau 10 phút trang báo job `failed` (worker không nhận việc); chạy `docker compose start worker` để khôi phục | [điền] |
| Hủy giữa chừng | Bấm **Hủy** khi đang phân tích | Trang hiện đã hủy; DynamoDB `outcome = cancelled` | [điền] |
| Nhiều hợp đồng cùng lúc | Upload 3 hợp đồng liên tiếp | Lần lượt xong cả 3, không job nào bị mất | [điền] |
| Đăng nhập sai | Nhập sai mật khẩu | Thông báo lỗi, không lộ email có tồn tại hay không | [điền] |
