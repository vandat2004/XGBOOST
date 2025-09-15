💳 Credit Scoring Web App

📌 Giới thiệu

Credit Scoring Web App là một ứng dụng web được xây dựng để dự đoán khả năng khách hàng gặp rủi ro tài chính dựa trên dữ liệu nhân khẩu học và thông tin tài chính từ bộ dữ liệu Give Me Some Credit.

Ứng dụng này kết hợp giữa mô hình học máy XGBoost và Flask Web Framework, cho phép người dùng nhập dữ liệu trực tiếp trên giao diện web và nhận kết quả dự đoán tức thì.

Bài toán này phản ánh tình huống thực tế trong lĩnh vực ngân hàng và tài chính, nơi các tổ chức cần đánh giá nhanh khả năng trả nợ của khách hàng trước khi cấp tín dụng.

🔎 Chức năng chính

Người dùng nhập các thông tin cần thiết (tuổi, thu nhập hàng tháng, số người phụ thuộc, lịch sử nợ xấu,…) vào biểu mẫu trên web.

Mô hình XGBoost đã huấn luyện sẵn sẽ xử lý dữ liệu và dự đoán:

✅ Khả năng tốt (ít rủi ro) – khách hàng có khả năng trả nợ cao.

⚠️ Nguy cơ xấu (rủi ro cao) – khách hàng có nguy cơ khó khăn tài chính.

Hiển thị tỷ lệ xác suất dự đoán (%) để người dùng tham khảo.

✨ Giao diện người dùng

Giao diện web được thiết kế với Bootstrap 5, gọn gàng và thân thiện.

Form nhập liệu có cấu trúc rõ ràng, giúp người dùng dễ dàng nhập dữ liệu.

Kết quả dự đoán hiển thị trực quan với biểu tượng và màu sắc phân biệt.

⚙️ Công nghệ sử dụng

Python 3 – ngôn ngữ lập trình chính.

Flask – web framework nhẹ để xây dựng backend.

Bootstrap 5 – tạo giao diện đẹp và responsive.

XGBoost – mô hình học máy mạnh mẽ cho bài toán phân loại mất cân bằng dữ liệu.

Pandas, NumPy, Scikit-learn – xử lý và tiền xử lý dữ liệu.

Joblib – lưu và tải lại mô hình cùng pipeline.

🎯 Ý nghĩa và Ứng dụng

Minh họa cách ứng dụng Machine Learning trong lĩnh vực tài chính – tín dụng.

Giúp sinh viên làm quen với quy trình từ huấn luyện mô hình đến triển khai web app.

Tạo ra công cụ dự đoán trực quan, thay thế việc chạy code trên console khô khan.

Có thể mở rộng để xử lý nhiều mô hình khác, thêm dashboard quản lý hoặc tích hợp API.

<img width="690" height="375" alt="{B8F4211F-4EC0-4D74-ACDD-46D2D85AD52E}" src="https://github.com/user-attachments/assets/b945a708-3f82-4fc1-ab39-caf74860a1a6" />
