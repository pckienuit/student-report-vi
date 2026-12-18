# Nghiên cứu và giới hạn

Phạm vi kiểm chứng: đối chiếu tiêu đề, tác giả và abstract trên arXiv, không phải rà soát toàn bộ phương pháp hoặc tái lập thí nghiệm. Quy tắc trong `SKILL.md` là tổng hợp biên tập thực hành, không phải nguyên văn kết luận nghiên cứu.

## Ngôn ngữ và độ dài

- **Kobak et al., Delving into LLM-assisted writing in biomedical publications through excess vocabulary.** Science Advances 2025, preprint từ 2024. Abstract bản kiểm tra mô tả hơn 15 triệu tóm tắt PubMed và sự tăng đột ngột của một số từ chỉ phong cách. Phân tích cấp tập văn bản, không chứng minh một từ đơn lẻ xác định tác giả AI hoặc mọi từ đều tăng hàng trăm lần.[1]
- **Terčon & Dobrovoljc, Linguistic Characteristics of AI-Generated Text: A Survey (2025).** Tổng hợp quan sát về phong cách trang trọng, ít cá nhân, lặp và độ đa dạng từ thấp hơn. Tác giả lưu ý nghiên cứu thiên về tiếng Anh và họ GPT, thiếu kiểm tra độ nhạy prompt. Không biến thành định luật cho tiếng Việt.[2]
- **Sharma et al., Towards Understanding Sycophancy in Language Models.** Phản hồi con người có thể khuyến khích đáp án hợp niềm tin người dùng hơn sự thật. Nghiên cứu sự chiều ý, không chứng minh mọi lời khách sáo là nói dối hay RLHF giải thích hết mọi thói quen ngôn ngữ.[3]
- **Çalık & Akkuş, Enhancing Human-Like Responses in Large Language Models.** Preprint 2025; bản cập nhật ghi trình bày tại workshop PerFM thuộc AAAI-26. Abstract đề cập fine-tuning, mạch lạc hội thoại và các hướng tăng tính giống người. Không suy ra prompt ngắn đã chứng minh hiệu quả tiếng Việt; workshop không đồng nghĩa main track AAAI.[4]
- **Saito et al., Verbosity Bias in Preference Labeling by Large Language Models (2023).** Trong thiết lập nghiên cứu, GPT-4 thiên về đáp án dài hơn con người; LLM đôi khi thích đáp án dài khi chất lượng tương tự. "Đôi khi", không phải "luôn luôn".[5]
- **Dubois et al., Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators (COLM 2024).** Kiểm soát độ dài để giảm thiên kiến bộ chấm và tăng độ vững trước thao túng độ dài. Không chứng minh mọi mô hình đứng đầu chỉ nhờ nói dài hoặc mọi giải thích dài đều vô ích.[6]

## Tiếng Việt

- **Tran et al., Vietnamese AI Generated Text Detection (2024).** ViDetect gồm 6.800 bài luận, 3.400 do người viết; đánh giá mô hình phân loại. Abstract không hỗ trợ kết luận "thiếu hoàn toàn tình thái từ", "dễ nhận diện nhờ n-gram thấp" hoặc danh sách từ cấm tiếng Việt đã xác lập.[7]
- **Truong et al., Crossing Linguistic Horizons: Finetuning and Comprehensive Evaluation of Vietnamese Large Language Models (2024).** Fine-tuning và đánh giá với 10 tác vụ, 31 thước đo; nhấn mạnh chất lượng dữ liệu. Không dùng để khẳng định mô hình "tư duy bằng vector tiếng Anh rồi chiếu sang tiếng Việt" hay đã chứng minh toàn bộ hiện tượng văn dịch.[8]
- **Tran et al., How Robust Are LLMs to Vietnamese Dialects? (2026).** VialectBench kiểm tra độ ổn định trước biến thể phương ngữ, báo cáo suy giảm và khác biệt giữa các nhóm. Nghiên cứu độ vững khi hiểu đầu vào, không chứng minh AI "chỉ biết văn hành chính" hoặc luôn chuyển sang giọng thông cáo.[9]

## Ranh giới suy luận
Không gán mẹo bỏ từ đệm, dùng chủ động, chọn xưng hô hay giảm danh từ hóa thành kết quả đã kiểm chứng ở người đọc tiếng Việt. Không gọi dài dòng là "sợ trách nhiệm" của mô hình khi thiếu nghiên cứu nhân quả. Không hứa prompt chữa triệt để. Không dùng văn phong làm bằng chứng chắc chắn về tác giả.

## Sources

[1] https://arxiv.org/abs/2406.07016
[2] https://arxiv.org/abs/2510.05136
[3] https://arxiv.org/abs/2310.13548
[4] https://arxiv.org/abs/2501.05032
[5] https://arxiv.org/abs/2310.10076
[6] https://arxiv.org/abs/2404.04475
[7] https://arxiv.org/abs/2405.03206
[8] https://arxiv.org/abs/2403.02715
[9] https://arxiv.org/abs/2608.10414
