# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách (2 cách) | `sub_choice` (`"1"` hoặc `"2"`); nếu `"2"` nhập thêm `start_input` (`str`) | - Cách `1`: chuỗi `KH... -> None` và `Tổng: <n> khách`<br>- Cách `2`: tối đa 3 dòng `<vị trí>. <Mã>` (ở gần cuối ít hơn 3 khách thì in bấy nhiêu) | - Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- Danh sách trống khi xem trang: `Lỗi: Danh sách đặt cọc đang trống`<br>- Vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2. Khách đặt cọc | `code_input` (`str`) | Thêm vào cuối (`tail`), in `Đã nhận cọc của <KHxxx>, vị trí <n>.` | - Sai dạng: `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>- Đã có: `Lỗi: Khách <KHxxx> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | `code_input` (`str`), `pos_input` (`str` trong `1..n+1`) | Chèn đúng vị trí (cập nhật `head` nếu vị trí `1`, cập nhật `tail` nếu vị trí `n + 1`), in `Đã chèn <KHxxx> vào vị trí <k>.` | Kiểm tra mã trước, vị trí sau:<br>- Lỗi mã như Chức năng 2<br>- `Lỗi: Vị trí phải là số nguyên`<br>- `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất theo vị trí | `pos_input` (`str` trong `1..n`) | Xóa node tại vị trí `k` (lùi `tail` nếu xóa vị trí `n`), in `Đã hủy suất của <KHxxx> (vị trí <k>).` | - Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`<br>- `Lỗi: Vị trí phải là số nguyên`<br>- `Lỗi: Vị trí phải từ 1 đến <n>` |
| Menu chính (1–5) | `choice` (`str`) | Chạy chức năng 1–4; chọn `5` in `Đã lưu danh sách đặt cọc. Tạm biệt!` và thoát | Nhập ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```plaintext
BƯỚC 1: Khởi tạo danh sách mẫu customers = make_list() (KH101 -> ... -> KH105 -> None).
BƯỚC 2: Vòng lặp chính (while True):
    2.1. In menu chính 1..5 và đọc choice.
    2.2. Rẽ nhánh theo choice:
        - "1": hỏi cách xem ("1": in to_text() + tổng; "2": đọc vị trí bắt đầu, gọi page() in tối đa 3 khách).
        - "2": đọc mã khách -> gọi deposit(customers, code) thêm vào cuối qua tail.
        - "3": đọc mã khách và vị trí -> gọi prioritize(customers, code, pos) (check_code trước, parse_position sau).
        - "4": đọc vị trí -> gọi cancel_at(customers, pos) xóa node và cập nhật head/tail nếu ở hai biên.
        - "5": in lời chào tạm biệt và break.
        - Khác: in thông báo lựa chọn không hợp lệ.
```

## 3. Sơ đồ con trỏ khi chèn, hủy

1. **Chèn vào vị trí `1` (`insert_at(0, X)` — trước `head`):**
   - `X.next = head`, sau đó **`head` đổi sang `X`** (nếu danh sách trước đó rỗng thì **`tail` cũng đổi sang `X`**):
   ```plaintext
   head (mới)       head (cũ)          tail
     ↓                ↓                 ↓
    [X] ──────────► [KH101] ──► ... ──► [KH105] ──► None
   ```
2. **Chèn vào vị trí giữa `k` (`insert_at(k - 1, X)`, với $2 \le k \le n$):**
   - Đi tới node thứ `k - 1` (`prev_node`). Gán `X.next = prev_node.next`, rồi **`prev_node` đổi `next` sang `X`** (`head` và `tail` không đổi):
   ```plaintext
   ... ──► [prev_node] ──► [X] ──► [node cũ thứ k] ──► ...
   ```
3. **Chèn vào vị trí `n + 1` (`insert_at(n, X)` — sau cuối):**
   - `prev_node` dừng tại `tail` cũ; `X.next = None`, **`tail` cũ đổi `next` sang `X`**, và **`tail` cập nhật sang `X`**:
   ```plaintext
                     tail (cũ)      tail (mới)
                         ↓              ↓
   [KH101] ──► ... ──► [KH105] ──────► [X] ──► None
   ```
4. **Hủy vị trí cuối `n` (`remove_at(n - 1)`):**
   - Nếu $n = 1$: cả **`head` và `tail` đều về `None`**.
   - Nếu $n \ge 2$: đi tới node áp cuối `prev_node` (vị trí `n - 1`), **`prev_node` đổi `next` thành `None`**, và **`tail` lùi về `prev_node`**:
   ```plaintext
                     tail (mới)      (bị tháo rời)
                         ↓                 ↓
   [KH101] ──► ... ──► [prev_node] ──► None    [KH105]
   ```

## 4. Số node đi qua và Big-O

Với vị trí `k` đếm từ `1` (chỉ số `index = k - 1` đếm từ `0`) trên danh sách $n$ khách:

| Phương thức | Số node đi qua (vị trí `k`) | Big-O |
|---|---|---|
| `get(k - 1)` | Đi qua `k` node (từ `head` qua `k - 1` bước `next`) | **$O(n)$** *(xấu nhất `k = n`)* |
| `insert_at(k - 1, x)` | - `k = 1`: đi qua `0` node ($O(1)$)<br>- `k >= 2`: dừng ở node thứ `k - 1` (đi `k - 2` bước `next` từ `head`) | **$O(n)$** *(xấu nhất `k = n + 1`)* |
| `remove_at(k - 1)` | - `k = 1`: xét `1` node `head` ($O(1)$)<br>- `k >= 2`: dừng ở node thứ `k - 1` rồi tháo node thứ `k` | **$O(n)$** *(xấu nhất `k = n`)* |
| `page(customers, k)` | Duyệt `count()` ($n$ node) + đi từ `head` đến vị trí `k` rồi đọc tối đa `3` (`PAGE_SIZE`) node kế tiếp | **$O(n)$** |

## 5. So với list Python

Khi **chèn một khách ưu tiên vào vị trí `1` (đầu danh sách)**:
- **Danh sách liên kết đơn (`PreorderList.insert_at(0, value)`):** Chỉ cấp phát 1 `Node`, gán `new_node.next = self.head` và `self.head = new_node` (kèm cập nhật `tail` nếu rỗng). Không có phần tử nào phía sau phải di chuyển $\rightarrow$ tốn thời gian hằng số **$O(1)$** (`0` phần tử bị dịch).
- **`list` Python (`customers.insert(0, value)`):** Các tham chiếu nằm liền kề trong mảng động, nên để mở ô trống ở chỉ số `0`, Python bắt buộc phải **dồn toàn bộ $n$ tham chiếu hiện có sang phải 1 ô** (và có thể phải cấp phát vùng nhớ mới nếu đầy) $\rightarrow$ tốn thời gian tuyến tính **$O(n)$** ($n$ tham chiếu bị dịch).
