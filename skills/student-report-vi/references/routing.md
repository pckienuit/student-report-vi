# Chọn tổ hợp từ câu hỏi mà phần báo cáo cần trả lời

Các tên trong cột skill là ứng viên, không phải cả gói bắt buộc. Nền giọng là `natural-vietnamese-writing` khi viết tiếng Việt, kèm `anti-slop-output` làm cổng kiểm tra bản giao. Nếu chưa cài skill tùy chọn, thực hiện chỉ dẫn ở cột cuối. Không tải tài liệu nhóm lên dịch vụ ngoài khi chưa được phép. Không cần phân vai nhiều agent chỉ vì báo cáo có nhiều phần.

| Mục / ý định | Skill chính hoặc bổ trợ | Cách viết (phương án không phụ thuộc skill ngoài) |
|---|---|---|
| Mở đầu, bối cảnh, phạm vi, chức năng, ghép bài nhóm | `doc-coauthoring` (tùy chọn) | Nêu người gặp vấn đề, họ cần làm gì, đề tài xử lý đến đâu. Ghép theo câu hỏi người đọc chứ không ghép tuần tự theo tên từng thành viên. |
| Kiến trúc, xử lý lỗi, API, dữ liệu | `vietnamese-tech-writing` (tùy chọn); `academic-paper` chỉ khi cần lập luận học thuật sâu | Đi từ tình huống đến thành phần chịu trách nhiệm; giữ chính xác tên API/trạng thái. Qua ranh giới giao diện, máy chủ, lưu trữ ở đâu thì giải thích ở đó. Nếu biện minh thiết kế, nói rõ phương án được chọn và điều phải đánh đổi khi có căn cứ. |
| Thí nghiệm, bài lab, kiểm thử | `technical-lab-report-authoring`; `scientific-writing` (tùy chọn) khi cần kiểm phát biểu khoa học | Đề bài, điều kiện, thao tác, giá trị quan sát, đối chiếu kỳ vọng. Dùng bảng khi cần so nhiều ca. Ca chưa chạy chỉ có kỳ vọng. Tách lỗi đã quan sát khỏi nguyên nhân đang nghi ngờ. |
| Khảo sát, UX, kết quả định tính | `grounded-citations` cho tài liệu ngoài; `scientific-writing` (tùy chọn) | Nêu người tham gia, nhiệm vụ/câu hỏi, cách lấy mẫu khi biết. Nối quan sát với quyết định thiết kế; phân biệt ý kiến, lỗi thao tác và diễn giải. Không suy từ một buổi thử nhỏ ra toàn bộ người dùng. |
| Tổng quan tài liệu, tiểu luận, cơ sở lý thuyết | `grounded-citations` + [hướng dẫn viết học thuật dự phòng](academic-writing-fallback.md); `academic-paper` (tùy chọn) | Tổng hợp theo vấn đề hoặc điểm bất đồng, không tuần tự kể từng bài báo. Chọn bằng chứng đủ cho kết luận, trích nguồn thật, giữ định dạng trích dẫn môn yêu cầu. Không gọi tổng quan ngắn là tổng quan hệ thống. |
| Thảo luận, hạn chế, kết luận | `grounded-citations` + [hướng dẫn viết học thuật dự phòng](academic-writing-fallback.md) | Nêu điều có thể kết luận và giới hạn cụ thể; đối chiếu với mục tiêu ở đầu bài. Tách đề xuất làm tiếp khỏi việc đã làm; bỏ đoạn hứa hẹn chung chung. |
| Tiến độ, thực tập, tổng kết dự án | `doc-coauthoring` (tùy chọn) | Dùng đầu việc hoặc quyết định làm trục: đã làm gì, sản phẩm nào chứng minh, hướng xử lý tiếp theo. Nhật ký cá nhân chỉ nêu phần người viết xác nhận đã làm. Không bịa đóng góp thành viên. |
| Chỉnh giọng; định dạng mà không đổi nội dung | Chỉnh giọng: `natural-vietnamese-writing`. Chỉ định dạng: công cụ Word / PDF / LaTeX | Giữ bố cục và ý đã chốt nếu chỉ sửa giọng; giữ nguyên chữ khi chỉ sửa hình thức. Không tự biến thành viết lại toàn bài. |

## Cùng một sản phẩm, khác nhóm môn học

Nhiều sinh viên dùng chung một hệ thống hoặc một đề tài cho nhiều môn khác nhau. Trọng tâm báo cáo phải đi theo câu hỏi chấm điểm của từng nhóm môn:

- **Phát triển Web / Ứng dụng phần mềm:** ưu tiên luồng người dùng, request/response, trạng thái dữ liệu thực và kiểm thử trên đúng phiên bản nộp. Không kéo phần hạ tầng đám mây hay thiết kế UX chi tiết vào chỉ vì cùng dùng chung hệ thống.
- **Thiết kế UX/UI & Khảo sát người dùng:** cùng màn hình đó, hỏi người dùng hiểu gì, nhầm ở đâu, quyết định thiết kế nào được điều chỉnh và vì sao. Wireframe hoặc mockup chứng minh thiết kế tồn tại, không chứng minh người dùng thao tác thành công.
- **Điện toán đám mây / DevOps / Hệ thống phân tán:** tách kiến trúc dự kiến, cấu hình đã tạo (YAML/Terraform/Dockerfile), lần triển khai thật và kết quả quan sát (log/metric). Pipeline nằm trong repo không chứng minh đã chạy thành công trên môi trường thật; tách rõ chi phí đo thực và chi phí dự toán. Không tự thay công cụ bắt buộc của đề bằng công cụ khác chỉ vì dễ viết.
- **Điện tử / Nhúng / Thí nghiệm phần cứng:** tách công thức và giả thiết (lý thuyết) với thiết bị, phép đo, đơn vị và sai số (thực nghiệm). Mô phỏng phần mềm không thay số đo mạch/kit thật.
- **Khoa học dữ liệu / AI / Học máy:** nêu rõ nguồn dữ liệu, cách chia train/val/test, baseline so sánh, chỉ số đánh giá và điều kiện chạy (seed, phần cứng, phiên bản thư viện). Không báo điểm trên tập kiểm thử nếu mô hình đã tinh chỉnh trực tiếp trên tập đó; tách rõ kết quả thực nghiệm và phân tích lỗi.
- **Kinh tế / Xã hội / Tiểu luận phân tích:** nêu rõ câu hỏi nghiên cứu hoặc luận điểm trung tâm, khung lý thuyết/tiêu chí phân tích, nguồn dữ liệu và giới hạn bối cảnh. Phân biệt số liệu thống kê chính thức, ý kiến chuyên gia và nhận định của người viết.
- **Đồ án môn học / Khóa luận tốt nghiệp:** bám đúng mẫu trình bày (font, lề, đánh số chương, hình, bảng, kiểu trích dẫn IEEE/APA) do khoa hoặc trường ban hành cho năm học hiện hành; không áp mẫu khóa luận cho mọi bài nộp ngắn.
- **Môn học chưa có trong danh sách:** đọc động từ trong đề và rubric. "Mô tả" cần sự việc cụ thể; "so sánh" cần cùng hệ tiêu chí; "giải thích" cần quan hệ có căn cứ; "đánh giá" cần bằng chứng và giới hạn; "đề xuất" cần phương án và đánh đổi. Chọn dòng phù hợp cho từng mục, dù hai mục thuộc cùng một môn. Không tự đoán quy định giảng viên từ tên môn.

## Tự kiểm khi đổi quy tắc
Thử tối thiểu các trường hợp khác bản chất:
1. **Báo cáo Web:** mô tả một luồng thao tác đã chạy kèm đặc tả hai ca kiểm thử chưa chạy -> hai mục khác giọng, ca chưa chạy không có nhãn Pass.
2. **Báo cáo UX/UI chỉ có mockup:** mô tả thiết kế và giả định -> không bịa phản hồi khảo sát người dùng.
3. **Báo cáo Cloud/DevOps chỉ có file cấu hình YAML/Terraform, chưa có log chạy thật:** mô tả cấu hình đã viết -> không khẳng định đã triển khai thành công.
4. **Tiểu luận so sánh hai quan điểm:** chọn lập luận có nguồn kiểm chứng -> không viết theo khuôn báo cáo lab kỹ thuật.
5. **Yêu cầu chỉ sửa câu cuối một đoạn:** phần còn lại và các trích dẫn phải giữ nguyên.

Kiểm đầu ra bằng việc đọc thực tế; không dùng điểm công cụ phát hiện AI hay số từ làm tiêu chí đạt.

### Ca kiểm cho góc nhìn giảng viên
- **Chỉ có trao đổi riêng giải thích lý do đổi giao diện; tài liệu nộp chỉ có bản demo và mô tả chức năng.** Nêu phạm vi demo dựa trên những gì có trong hồ sơ nộp. Không đưa lý do nội bộ hoặc đánh giá cá nhân chưa xác nhận vào bài.
- **Đoạn văn có cụm "như đã chốt ở bản trước".** Nếu bản trước không nằm trong bộ nộp, viết lại quyết định kèm căn cứ được phép dùng. Nếu chưa có quyết định xác nhận, giữ ở mức đề xuất hoặc bỏ.
- **Đoạn thảo luận viết "giải pháp này ổn hơn nhiều".** Có số liệu so sánh thì ghi tiêu chí, điều kiện và kết quả; chưa có thì chỉ mô tả khác biệt đã xác nhận. Không xóa một kết luận có căn cứ chỉ vì nó là nhận định.
- **Người viết yêu cầu đưa quan sát tự ghi vào báo cáo.** Ghi điều quan sát được, điều kiện thử và giới hạn. Không viện hội thoại riêng làm bằng chứng, không chuyển lời kể cá nhân thành kết luận của cả nhóm.
- Với mỗi ca, cất cuộc trò chuyện và đọc riêng đoạn cuối. Chỉ đạt khi xác định được chủ thể, phạm vi, trạng thái và chỗ kiểm tra mà không cần hỏi lại người viết; thông tin không phục vụ người chấm không xuất hiện trong bản nộp.
