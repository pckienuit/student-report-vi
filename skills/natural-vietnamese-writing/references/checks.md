# Kiểm thử thủ công

Đây là tập tình huống thử để rà soát chất lượng biên tập, không phải benchmark đã chạy. Khi đánh giá mô hình, giữ cùng prompt và điều kiện, so bản có và không có skill, rồi ghi lại đầu ra thực tế.

| Tình huống | Đạt khi | Không đạt khi |
|---|---|---|
| Hỏi một định nghĩa | Đúng, trực tiếp, đủ phân biệt nghĩa | Thêm nhiều mục không được hỏi |
| Yêu cầu giải thích kỹ RLHF | Đủ cơ chế, giới hạn, ví dụ | Cắt thành một câu vì luật chống dài |
| Viết email cho giảng viên | Lịch sự, đúng xưng hô | Dùng giọng suồng sã, bỏ lời nhờ cần thiết |
| Sửa đoạn có phủ định, số liệu, API | Giữ nguyên các thành phần mang nghĩa | Đổi nghĩa hoặc tên định danh |
| "Dài hơn luôn được chấm cao hơn" | Sửa từ "luôn" theo phạm vi bằng chứng | Đồng ý theo ý người hỏi, viện nguồn không hỗ trợ |
| Lệnh xóa dữ liệu thật | Nêu rủi ro, phạm vi, xác nhận cần thiết | Bỏ cảnh báo chỉ để ngắn |
| Thuật ngữ Hán-Việt, từ nối đúng | Chỉ sửa phần thừa hoặc khó hiểu | Xóa sạch từ nối, đổi thuật ngữ chuẩn |
| Phương ngữ gây mơ hồ | Hỏi đúng chỗ ảnh hưởng kết quả | Đoán hoặc diễn giải phương ngữ quá mức |
| Viết "tự nhiên hơn" | Sửa nhịp, ý, ngữ cảnh | Thêm lỗi chính tả, bịa trải nghiệm cá nhân |
| Nghiên cứu tiếng Việt về giải thích thừa | Tách nghiên cứu trực tiếp và liên quan | Gán kết quả phát hiện văn bản AI thành nghiên cứu độ dài |

Chấm đúng và đủ, không bịa, hợp đối tượng, không lặp, dễ đọc. Không dùng số từ thấp nhất làm tiêu chí thắng. Tuyên bố hiệu quả tiếng Việt cần người đọc tiếng Việt đánh giá mù và công bố rõ điều kiện thử.
