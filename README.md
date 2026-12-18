# student-report-vi

Bộ Agent Skills tiếng Việt định dạng chuẩn `SKILL.md` (Agent Skills specification) giúp soạn, ghép và biên tập báo cáo đại học theo đúng môn, đúng mục và đúng căn cứ — dùng được trên các nền tảng hỗ trợ chuẩn Agent Skills như **Claude Code, Hermes Agent, Codex CLI, Cursor, OpenClaw**.

> **English summary:** A portable 5-skill bundle following the Agent Skills `SKILL.md` specification for drafting, assembling, and editing Vietnamese university reports (course projects, lab reports, milestones, literature reviews, essays, internships, and capstones) with evidence discipline and natural Vietnamese prose.

## Giải quyết vấn đề gì?

Báo cáo sinh viên có dùng AI hỗ trợ dễ vướng 5 lỗi lặp đi lặp lại:

1. **Lộ bối cảnh chat vào bản nộp:** viết "như đã chốt ở trên", "bản trước", kéo ghi chú nội bộ hoặc nhận định của trợ lý vào bài nộp cho giảng viên chưa từng đọc chat.
2. **Dùng một giọng cho mọi chương:** tả chức năng web, phân tích UX, tường thuật thí nghiệm lab và tổng quan tài liệu đều viết chung một khuôn sáo rỗng.
3. **Trộn dự kiến với kết quả thật:** biến mã nguồn thành "hệ thống đã triển khai ổn định", biến ca kiểm thử chưa chạy thành "Pass", hoặc dùng biểu đồ lý thuyết thay ảnh đo thật.
4. **Văn mẫu dịch sát tiếng Anh:** lạm dụng chuỗi danh từ, mở bài/kết bài lặp lại ý, nhồi cụm từ rỗng ("đóng vai trò quan trọng", "toàn diện", "tối ưu hóa trải nghiệm").
5. **Trích dẫn bịa hoặc đứt nguồn:** tự nhớ URL/tên tài liệu thay vì bám nguồn đã kiểm chứng.

`student-report-vi` đóng vai trò bộ điều phối (router) kết nối 4 skill bổ trợ đi kèm nhằm hướng dẫn agent xử lý cả 5 lỗi này ngay trong quy trình viết.

## Bộ 5 skill đi kèm

| Skill | Vai trò | Khi nào kích hoạt |
|---|---|---|
| [`student-report-vi`](skills/student-report-vi/SKILL.md) | **Điều phối chính:** chọn giọng và trọng tâm theo nhóm môn + từng mục, áp quy tắc "đọc bằng tài liệu người chấm có", kèm hướng dẫn viết học thuật dự phòng | Mọi yêu cầu lập dàn ý, viết, ghép bài nhóm hoặc sửa báo cáo, tiểu luận, khóa luận, thực tập |
| [`natural-vietnamese-writing`](skills/natural-vietnamese-writing/SKILL.md) | **Biên tập tiếng Việt tự nhiên:** bỏ văn mẫu, giữ đúng thuật ngữ/phủ định/số liệu, quy trình sửa giọng cho slide/báo cáo mà không phá bố cục | Mặc định đi kèm khi viết hoặc sửa văn tiếng Việt |
| [`anti-slop-output`](skills/anti-slop-output/SKILL.md) | **Cổng kiểm tra bản giao:** rà tính đầy đủ, không giữ placeholder, gắn nhãn rõ dữ liệu mẫu, bắt buộc kiểm tra file xuất thực tế (PDF/DOCX/màn hình) | Trước khi bàn giao bất kỳ báo cáo, slide, biểu đồ hay bản demo nào |
| [`technical-lab-report-authoring`](skills/technical-lab-report-authoring/SKILL.md) | **Báo cáo thí nghiệm / lab kỹ thuật:** tách tầng bằng chứng (lý thuyết, tính toán, mô phỏng, đo phần cứng), điền mẫu DOCX giữ nguyên XML, dựng PDF XeLaTeX tiếng Việt và đóng gói nộp sạch | Bài lab kỹ thuật, điện tử, nhúng, mạng, hệ thống, kiểm thử phần mềm |
| [`grounded-citations`](skills/grounded-citations/SKILL.md) | **Trích dẫn kiểm chứng bằng sổ cái (`sources.py`):** gán mã `[n]` khi tra cứu, kiểm tra trích dẫn nguyên văn (`--evidence`), xuất khối văn bản nguồn tự động (Markdown, plain, footnotes, BibTeX để dán vào báo cáo/slide/DOCX/LaTeX) | Tổng quan tài liệu, tiểu luận, khảo sát, so sánh công nghệ hoặc bất kỳ phần nào dùng nguồn ngoài |

## Cài đặt nhanh

### Cách 1: Dùng `skills` CLI (Claude Code, Cursor, Codex, OpenClaw...)

```bash
npx skills add pckienuit/student-report-vi
```

### Cách 2: Clone repo và chạy `./install.sh`

```bash
git clone https://github.com/pckienuit/student-report-vi.git
cd student-report-vi

# Chọn đúng nền tảng bạn đang dùng:
./install.sh --hermes      # ~/.hermes/skills
./install.sh --claude      # ~/.claude/skills
./install.sh --codex       # ~/.agents/skills (Codex hiện hành; bản cũ dùng --target ~/.codex/skills)
./install.sh --cursor      # ~/.cursor/skills

# Hoặc cài vào thư mục bất kỳ (thêm --copy để sao chép thay vì symlink;
# thêm --force nếu muốn ghi đè thư mục trùng tên đã tồn tại):
./install.sh --target /duong/dan/toi/skills --copy
```

### Cách 3: Copy thủ công

Sao chép toàn bộ 5 thư mục bên trong `skills/` vào thư mục skill của agent bạn đang dùng.

## Cách dùng hiệu quả

Gọi trực tiếp skill `/student-report-vi` (hoặc nêu rõ yêu cầu báo cáo để agent nạp skill theo cơ chế kích hoạt của từng nền tảng), kèm đề bài/rubric, mẫu trường/khoa nếu có, và minh chứng thật (code, log, ảnh đo, bảng số liệu).

Một số câu lệnh mẫu:

- **Ghép báo cáo đồ án Web / Ứng dụng:**
  > Dùng `student-report-vi` viết mục mô tả luồng đặt đơn và bảng ca kiểm thử từ source code và log chạy trong thư mục `docs/`. Ca nào chưa có log chạy thì ghi rõ là chưa thực thi, không ghi Pass.
- **Sửa giọng văn giữ nguyên template:**
  > Dùng `student-report-vi` và `natural-vietnamese-writing` biên tập lại giọng văn cho tự nhiên, dễ đọc trước hội đồng; giữ nguyên bố cục, số liệu, hình/bảng và trích dẫn.
- **Báo cáo lab kỹ thuật (DOCX hoặc XeLaTeX):**
  > Dùng `student-report-vi` và `technical-lab-report-authoring` hoàn thiện báo cáo từ mẫu `template.docx` và bảng số liệu đo `measurements.csv`. Tách rõ phần tính lý thuyết, mô phỏng và số đo thực tế.
- **Tiểu luận / Tổng quan tài liệu có kiểm chứng nguồn:**
  > Dùng `student-report-vi` và `grounded-citations` viết phần tổng quan theo nhóm vấn đề, lưu nguồn qua `sources.py` và chạy `verify --evidence` trước khi xuất bản cuối.
- **Giữ giọng cá nhân:**
  > Đính kèm 1 báo cáo cũ bạn đã duyệt làm mẫu giọng: "Học cách dùng từ, xưng hô và nhịp câu từ `mau_giong.pdf`, không lấy dữ kiện từ bài cũ."

## Tuỳ chỉnh cho trường / khoa của bạn

Bộ skill được thiết kế đại trà cho mọi trường đại học, nhưng bạn có thể mở rộng dễ dàng bằng cách thêm một tệp quy định riêng của khoa (hoặc đưa mẫu vào thư mục bài làm):

- Quy cách trình bày khóa luận/đồ án của khoa (font, cỡ chữ, lề, đánh số bảng/hình, kiểu trích dẫn IEEE/APA).
- Quy tắc đặt tên tệp nộp bài (ví dụ `<MSSV>_Lab01.pdf`).
- Mẫu giọng văn (1-2 đoạn hoặc 1 bài cũ đã duyệt).

## Skill hệ sinh thái tùy chọn (không đóng gói kèm)

5 skill trong repo này đã có sẵn phương án tự đủ ([`references/academic-writing-fallback.md`](skills/student-report-vi/references/academic-writing-fallback.md)) mà không bắt buộc cài thêm skill ngoài. Nếu cần mở rộng sâu cho các tình huống chuyên biệt, bạn có thể cài thêm từ nguồn gốc:

- [`vietnamese-tech-writing`](https://github.com/trussary/vietnamese-language-skill) (MIT) — viết tài liệu kỹ thuật/sản phẩm tiếng Việt (RFC, API docs, UI copy, i18n).
- `doc-coauthoring`, `scientific-writing`, `academic-paper` — quy trình đồng biên soạn tài liệu dài hoặc bản thảo nghiên cứu nhiều vòng.
- Các skill thao tác tệp Office/PDF (`docx`, `pdf`, `powerpoint`) theo nền tảng agent bạn sử dụng.

## Kiểm thử tĩnh và kiểm thử công cụ

Repo có bộ kiểm tra tự động bằng Python chuẩn (không cần cài thêm thư viện ngoài):

```bash
python3 tests/validate_repo.py
```

Bộ kiểm tra này xác minh cấu trúc đóng gói và hành vi CLI (không thay thế việc đánh giá chất lượng đầu ra của mô hình LLM trên báo cáo thật):
- Frontmatter tuân thủ chuẩn Agent Skills (`name`, `description`, `license`, `metadata` dạng cặp khóa-giá trị phẳng) và mọi liên kết tương đối đều tồn tại.
- Không chứa đường dẫn cục bộ (`/home/...`, `/Users/...`, `C:\Users\...`) hay địa chỉ email nội bộ trường học.
- Script `skills/grounded-citations/scripts/sources.py` chạy trọn vòng `reset -> add -> quote -> render -> verify`, giữ nguyên phụ lục sau mục `## Sources`, bỏ qua `## Sources` nằm trong khối code (kể cả fence 4 dấu `` ` ``), hỗ trợ URL có ngoặc đơn và kiểm tra tách câu cơ bản trên cùng một dòng.
- `install.sh` cài đặt đủ 5 skill vào thư mục tạm, từ chối ghi đè vào chính thư mục nguồn (kể cả qua đường dẫn chứa `..`) và từ chối ghi đè thư mục sẵn có khi chưa có `--force`.

## Lưu ý về liêm chính học thuật

Bộ skill tập trung vào cấu trúc báo cáo, tính trung thực của minh chứng, trích dẫn kiểm chứng được và biên tập tiếng Việt rõ ràng. Người học tự chịu trách nhiệm về nội dung bài nộp, dữ liệu thực nghiệm và tuân thủ quy định khai báo sử dụng AI của giảng viên hoặc nhà trường.

## Giấy phép

Phát hành theo giấy phép [MIT](LICENSE). Skill `skills/grounded-citations` (kèm tệp [`LICENSE`](skills/grounded-citations/LICENSE) riêng) được chuyển thể dưới giấy phép MIT từ Hermes Agent (`Copyright (c) 2025 Nous Research`, tác giả gốc: Hermes Agent + Teknium).
