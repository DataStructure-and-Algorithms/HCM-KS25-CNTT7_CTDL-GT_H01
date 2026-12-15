# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Phạm Việt Thành
- **Lớp:** CNTT7
- **Link repository:** https://github.com/DataStructure-and-Algorithms/HCM-KS25-CNTT7_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://gemini.google.com/app/94b4135d4d29b583

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS C:\Users\lenovo\Downloads\starter-kit\starter-kit> cd autofix
PS C:\Users\lenovo\Downloads\starter-kit\starter-kit\autofix> python -m pytest -q test_roi_hang.py
..                                                                                                                                                                        [100%]
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS C:\Users\lenovo\Downloads\starter-kit\starter-kit> & 'C:\Users\lenovo\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\lenovo\Downloads\starter-kit\starter-kit\autofix\kiem_chung.py'
TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
PS C:\Users\lenovo\Downloads\starter-kit\starter-kit> 

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | (Không có) |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng | Đúng | (Không có) |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng | (Không có) |
| TH4. Mã phiếu sửa không có trong hàng | Đúng | (Không có) |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất, phải duyệt tuần tự từ `head` đến hết `n` phần tử cuối hàng mới tìm thấy hoặc xác định không có `value`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thực hiện một số lượng cố định các phép gán lại con trỏ (`next`, `head`, `tail`) và giảm `_size` mà không phụ thuộc vào kích thước hàng đợi. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là O(n) vì danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn khi đã biết vị trí node, còn bước tìm kiếm tuần tự để định vị node có giá trị `value` từ đầu hàng vẫn tốn O(n) trong trường hợp xấu nhất.