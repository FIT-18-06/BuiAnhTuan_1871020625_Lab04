# FIT4112 · LAB04 · Clustering · Chương 4 theo đề cương
Đại học Đại Nam · Lê Công Hiếu · Smart Retail

Chuẩn bị 5 phút. Mở từng notebook trong Colab, tải ZIP khi được hỏi. Dùng cùng phiên hoặc tải gói đã cập nhật sang phiên thứ hai. Sửa TODO trong hộp mã và chạy ô ghi tệp. Kiểm tra bằng pytest. Mỗi bài 4 điểm, cấu trúc và kết quả 1 điểm, giải thích 1 điểm.

## Bài 1 · Theo dõi tâm cụm qua từng vòng · 35 phút

Ví dụ hai điểm 1 và 3 có tâm 2. Gán điểm, tính trung bình rồi lặp đến khi tâm không đổi. Giữ tâm cũ nếu cụm rỗng. Hàm kmeans_manual trả cặp (labels, centroids). Vì sao đổi tên cụm không đổi WCSS?

Cần xuất trong results/ — kmeans_iterations.png. Xem thêm các bảng và tệp được tạo ở ô ứng dụng.

## Bài 2 · Phân khúc khách hàng theo RFM · 50 phút

Recency đo bằng ngày, Frequency là số lượt, Monetary và giá trị giỏ tính bằng nghìn đồng. Ví dụ khách vừa mua hôm qua có Recency=1. So K từ 2 đến 6, đọc cả khuỷu tay và silhouette. Đặt tên nhóm bằng hai con số cụ thể. Giá trị giỏ phụ thuộc hai biến nào?

Cần xuất trong results/ — elbow_plot.png, customer_segments.png. Xem thêm các bảng và tệp được tạo ở ô ứng dụng.

Nộp bài 10 phút. Tải hai notebook đã lưu, thay đúng tệp trong notebooks/. Đổi submitted thành true trong submission.json. Nộp cả src, results và submission.json tại đúng thư mục. Không đưa mật khẩu vào mã.
