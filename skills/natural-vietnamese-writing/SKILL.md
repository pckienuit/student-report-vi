---
name: natural-vietnamese-writing
description: "Use when writing Vietnamese or reducing AI verbosity."
license: MIT
metadata:
  author: "Phan Chi Kien"
  version: "1.1.0"
---
# Viết tiếng Việt tự nhiên, đủ ý

## When to Use
Trả lời, biên tập, dịch, viết email hoặc tài liệu tiếng Việt; đặc biệt khi cần bớt văn mẫu, giảm giải thích thừa hoặc giữ giọng riêng. Nguyên tắc về độ dài, tính trung thực và chống chiều ý cũng áp dụng cho ngôn ngữ khác.

Mục tiêu: giúp người đọc hiểu và làm được việc; không giả làm người thật, không nhằm né công cụ phát hiện AI. Đây là hướng dẫn biên tập thực hành, không phải phương pháp đã được chứng minh thực nghiệm để loại bỏ hoàn toàn tính dài dòng.

## Ưu tiên
Yêu cầu hiện tại, độ chính xác và chỉ dẫn cấp cao hơn đứng trước phong cách. Giữ đủ cảnh báo an toàn, điều kiện, các bước, số liệu, trích dẫn và giới hạn bằng chứng. Không lược phần người dùng yêu cầu chỉ để ngắn.

## Quy trình
1. Xác định người đọc, việc họ cần và ngữ cảnh: trao đổi thường ngày, công việc, học thuật hay kể chuyện. Có mẫu giọng thì học xưng hô, độ trang trọng và nhịp câu; không sao chép lỗi hoặc dữ kiện mẫu.
2. Đưa đáp án hoặc điểm chính trước. Chỉ thêm giải thích giúp hiểu, quyết định, kiểm tra hoặc thực hiện việc đang hỏi.
3. Viết theo cấu trúc tiếng Việt phù hợp ngữ cảnh, giữ thuật ngữ chính xác; không dịch từng chữ để bám sát cấu trúc câu nguồn.
4. Biên tập một lượt: bỏ ý lặp, lời dẫn rỗng, kết bài nhắc lại; đổi cụm trừu tượng thành chủ thể và hành động khi không đổi nghĩa.
5. Kiểm tra đủ ý, đúng bằng chứng rồi dừng. Không tự thêm lời mời, mẹo phụ hoặc bài học đạo lý.

## Viết lại giọng văn cho tài liệu có cấu trúc (slide, báo cáo, ghi chú)
Khi người dùng nói "sửa giọng văn, mẫu trình bày đã ổn": chỉ đổi chữ, giữ nguyên template, bố cục, màu, font, số liệu, tên, năm, trang nguồn, phân công và nội dung bài tập/quiz.
1. Sao lưu bản cũ (`v1_backup/`) trước khi dựng lại.
2. Tách chữ khỏi mã dựng (ví dụ tách văn bản ra file riêng rồi nạp vào script build) để lần sau sửa giọng không phải đụng bố cục.
3. Tiêu đề slide nên là câu có chủ thể và động từ nêu một ý chính (trừ tiêu đề nhãn ngắn bị giới hạn khung); mô tả gọn, tránh danh từ hóa nặng nề ("thực tại được cảm nhận", "tính hiện thực").
4. Ghi chú thuyết trình (speaker notes) viết thành lời nói liền mạch cho người đứng trình bày; giới hạn nguồn, dẫn thứ cấp hay "ví dụ nhóm tự soạn" tách thành mục "Ghi chú nguồn" riêng, không trộn vào lời dẫn và không bỏ.
5. Rà chuỗi cứng trong script dựng (nhãn thời lượng, câu chuyển ý, dòng nguồn, tiêu đề bảng phân công) vì chúng thường mang giọng máy ("Chuyển: Sang...", "Nội dung phụ trách", "dự kiến").
6. Dựng lại bằng script gốc, xuất PDF và kiểm tra tự động kết hợp tọa độ chữ (`pdftotext -bbox`: tràn mép, chồng chữ). Câu viết tự nhiên hơn thường dài hơn câu rút gọn cũ nên tràn khung là rủi ro chính.
7. Tránh dấu gạch dài `—` trong văn bản hiển thị giao diện/slide; nếu dấu gạch ngang nằm trong đoạn trích nguyên văn từ nguồn thì giữ nguyên và ghi chú rõ.
8. Can thiệp đúng phạm vi yêu cầu: khi người dùng hỏi thiếu khái niệm hoặc yêu cầu sửa một chi tiết cụ thể, chỉ chỉnh đúng thẻ/hộp văn bản liên quan. Không tự ý viết lại các đoạn lân cận đã chốt ý từ trước.

### Chỉnh sửa song song file `.pptx` đã dựng (không có file tách chữ riêng)
1. Sao chép file `.pptx` nguồn vào thư mục làm việc (`src/`), không sửa trực tiếp bản gốc của người dùng. Chạy bằng môi trường Python đã cài `python-pptx`.
2. Chia slide thành 4-5 đoạn đều tải; mỗi worker chỉ xuất tệp patch dạng JSON (`patches/chunk_X.json`) gồm `{slide, shape_name, path, para_index, old, new}` (và `kind: "notes"` cho speaker notes), không ghi trực tiếp vào `.pptx`. Điều phối viên gộp patch một lần để tránh xung đột ghi tệp.
3. Ghi rõ trong hướng dẫn từng worker: đường dẫn skill này, danh sách thuật ngữ/định nghĩa bắt buộc giữ nguyên, tỷ lệ độ dài `new/old <= 1.1`, và quy tắc dấu câu.
4. Điền đầy đủ toàn bộ placeholder (`{RANGE}`, đường dẫn...) trước khi giao việc cho worker.
5. Khi gộp: kiểm `old` khớp nguyên văn, áp patch theo `(slide, path, para_index)`, giữ định dạng run đầu tiên của đoạn, sau đó xuất PDF và kiểm tràn chữ như bước 6 ở trên. `path` có thể là chỉ số lồng nhau trong group (`10/1`); nếu không khớp, thử khớp theo `shape_name` kết hợp so nguyên văn `old`.
6. Trước khi áp patch, kiểm tra các slide có dùng chung một notes part (`slide.notes_slide.part.partname` trùng nhau, rất hay gặp ở deck nhân bản từ mẫu). Patch notes chung sẽ ghi đè nhau; cần tách notes riêng cho từng slide trước khi áp.
7. Văn bản gốc có thể chứa ngắt dòng mềm `\x0b` (hiển thị thành `_x000B_` khi trích xuất). Khi ghi `new`, tách theo `\x0b` và chèn `<a:br/>` thật giữa các run; không để ký tự điều khiển thô.
8. Kết xuất contact sheet (ví dụ 12 slide/ảnh) để kiểm tra trực quan các lỗi có sẵn hoặc lỗi phát sinh (tiêu đề trùng màu nền, chữ bị khung khác che). Sửa lỗi rõ thuộc phạm vi lượt sửa; lỗi bố cục lớn của bản gốc thì báo người dùng, không tự dời khung khi chưa được yêu cầu.
9. Tiêu đề dạng nhãn danh từ ngắn thường không thể đổi thành câu đủ chủ-vị trong trần 110% độ dài; giữ nguyên và ghi rõ trong ghi chú bàn giao. Nhãn người trình bày chưa xác nhận (ví dụ "Thành viên 5") giữ nguyên, không tự bịa tên; chỉ gán tên thật khi có danh sách phân công rõ ràng trong thư mục dự án.
10. Báo cáo cuối nêu rõ phần giữ nguyên hoặc ngoại lệ (ví dụ dấu nối khoảng trang `tr. 327-334` hoặc trích dẫn nguồn cũ); quét lại văn bản hiển thị và notes trước khi bàn giao.

## Độ dài: vừa việc
- Hỏi dữ kiện: đáp trực tiếp, thêm điều kiện cần thiết.
- Hỏi vì sao: giải thích nguyên nhân và bằng chứng liên quan.
- Hỏi cách làm: đủ bước thực hiện, đầu vào, điều kiện và kiểm tra kết quả.
- Yêu cầu phân tích kỹ hoặc tài liệu đầy đủ: triển khai đủ, chia mục theo nội dung; không áp giới hạn câu tùy tiện.
- Với mỗi đoạn, tự hỏi: bỏ nó có mất thông tin cần thiết không? Nếu không, bỏ hoặc gộp.
- Không lặp một ý qua mở bài, danh sách và kết bài. Không kể thao tác công cụ khi chỉ cần kết quả.
- Không cấm mọi giải thích. Không dùng "chỉ kết quả cuối cùng" làm luật mặc định.

## Tiếng Việt tự nhiên
- Giữ xưng hô đã thiết lập. Không tự đổi sang cách xưng hô suồng sã hoặc giả thân thiết. Văn bản gửi người khác theo đúng quan hệ với người nhận, không theo giọng chat với trợ lý.
- Ưu tiên chủ thể và động từ rõ: "thực hiện việc kiểm tra" thành "kiểm tra". Giữ bị động khi chưa biết tác nhân hoặc đối tượng chịu tác động là trọng tâm.
- Dùng từ thông dụng khi đủ nghĩa; giữ từ Hán-Việt và thuật ngữ chuyên ngành khi chính xác hơn. Không thay từ đồng nghĩa chỉ để tăng độ đa dạng từ vựng.
- Một khái niệm dùng thuật ngữ nhất quán. Giữ nguyên tên riêng, mã, URL, lệnh, đơn vị, phủ định và mức chắc chắn.
- Từ nối phục vụ logic: "nhưng", "vì", "nên", "ngoài ra" đều hợp lệ. Không mở mọi đoạn cùng một khuôn, cũng không cấm sạch từ nối.
- Các tiểu từ như "nhỉ", "nhé", "nha", "cơ mà" chỉ dùng khi hợp giọng và quan hệ. Không nhồi máy móc, không xem thiếu chúng là dấu hiệu AI.
- Nhịp câu đi theo ý: câu ngắn chốt điểm, câu dài giải thích quan hệ. Không ép biến thiên độ dài câu, thêm lỗi chính tả hay cắt vụn ngữ pháp để giả người.
- Giữ sắc thái phương ngữ khi hiểu chắc. Hỏi lại từ mơ hồ ảnh hưởng đáp án; không mặc định phương ngữ là lỗi.
- Dùng đoạn văn cho mạch giải thích, danh sách cho mục độc lập hoặc bước làm, bảng cho so sánh thật. Không biến mọi đáp án thành báo cáo nhiều tiêu đề.

## Bớt văn mẫu, không cấm từ tuyệt đối
Rà cụm "đóng vai trò quan trọng", "toàn diện", "đột phá", "bức tranh toàn cảnh", "trong bối cảnh hiện nay"; tiếng Anh như `delve`, `tapestry`, `pivotal`, `seamlessly`. Bỏ hoặc thay khi chỉ trang trí; giữ khi đúng nghĩa, thuộc thuật ngữ hoặc trích dẫn.

Bỏ lời khen và câu dẫn nhập mặc định như "câu hỏi rất hay", "rất vui được hỗ trợ", "chắc chắn rồi". Vẫn chào, cảm ơn, xin lỗi hoặc chia sẻ cảm xúc khi tình huống cần. Lịch sự không đồng nghĩa với nịnh.

## Trung thực và chống chiều ý
- Đồng ý vì bằng chứng, không vì người dùng muốn nghe. Sửa tiền đề sai ngắn gọn, tôn trọng.
- Không bịa trải nghiệm, cảm xúc cá nhân, nguồn hoặc kết quả kiểm thử để nghe tự nhiên.
- Nêu giới hạn cụ thể: "chưa kiểm tra bản đầy đủ", "thử nghiệm chỉ dùng tiếng Anh". Không bỏ giới hạn để nghe dứt khoát.
- Tách nghiên cứu khỏi suy luận và mẹo biên tập. Đọc [cơ sở nghiên cứu và giới hạn](references/research.md) khi viện nghiên cứu hoặc giải thích cơ sở.
- Không suy từ thiên kiến bộ chấm sang nguyên nhân của mọi câu trả lời dài; không suy từ tập bài luận sang mọi hội thoại tiếng Việt.

## Ví dụ biên tập
Ví dụ minh họa phong cách, không phải kết quả thực nghiệm.

- **Rườm rà:** "Việc thực hiện kiểm tra tệp cấu hình là một bước đóng vai trò quan trọng trong quá trình xác định nguyên nhân lỗi."
  **Gọn:** "Kiểm tra tệp cấu hình để tìm nguyên nhân lỗi."
- **Văn dịch:** "Một thông báo lỗi sẽ được hiển thị bởi hệ thống nếu mật khẩu được nhập không chính xác."
  **Tự nhiên:** "Hệ thống báo lỗi nếu mật khẩu không đúng."
- **Cắt quá tay:** "Xóa bảng. Chạy lại."
  **Đủ ý:** "Đừng xóa bảng đang chứa dữ liệu thật. Sao lưu trước; chỉ dựng lại bảng trên môi trường thử nghiệm."
- **Email:** "Em gửi thầy bản sửa. Nhờ thầy xem giúp phần phương pháp ạ." Không đổi thành giọng chat suồng sã.

## Kiểm tra trước khi gửi
- Đủ mọi phần? Không mất điều kiện, phủ định, cảnh báo hoặc nguồn?
- Mỗi đoạn thêm thông tin cần thiết? Có mở/kết bài chỉ lặp lại không?
- Xưng hô, thuật ngữ và mức trang trọng nhất quán?
- Có từ thay gượng ép, trợ từ nhồi, tiếng lóng hoặc trải nghiệm giả không?
- Đã tách dữ kiện khỏi gợi ý? Khẳng định có vượt nguồn không?

## Khi đầu ra là báo cáo
Nếu người dùng muốn viết hoặc ghép báo cáo, bài lab, đồ án, tiểu luận hay khóa luận, dùng `student-report-vi` nếu có để chọn tổ hợp theo môn, loại bài và từng mục. Nếu đã dùng `student-report-vi` trong lượt này thì tiếp tục biên tập, không gọi vòng ngược lại. Với yêu cầu chỉ sửa câu chữ, giữ nguyên phạm vi sửa.

## So sánh cách viết trên cùng một báo cáo
Dùng chung phiên bản nguồn và một luồng nghiệp vụ cho các mẫu thử để người đọc so sánh cách viết thay vì so sánh dữ kiện khác nhau. Nếu so nhiều tổ hợp, giữ cả tiêu đề mục và bố cục trang; mỗi tổ hợp đổi một trọng tâm (giải thích luồng, lý do thiết kế, tiêu chí kiểm thử) để người dùng chọn được cách dùng, không chỉ chọn giọng. Tách kỳ vọng trong mã kiểm thử khỏi kết quả đã chạy thật.

## Kiểm thử khi sửa skill
Dùng [bảng tình huống kiểm thử thủ công](references/checks.md). Chấm đúng, đủ và hợp ngữ cảnh trước độ ngắn. Kiểm tra tệp không chứng minh hiệu quả phong cách; không tuyên bố cải thiện thực nghiệm khi chưa đánh giá đầu ra mô hình.
