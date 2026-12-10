"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        step = 0
        current = self.head
        while current is not None:
            if step == index:
                return current.value
            current = current.next
            step += 1
        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            new_node = Node(value, self.head)
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        prev_node = self.head
        step = 0
        while prev_node is not None and step < index - 1:
            prev_node = prev_node.next
            step += 1

        if prev_node is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value, prev_node.next)
        prev_node.next = new_node
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            removed_value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed_value

        prev_node = self.head
        step = 0
        while prev_node.next is not None and step < index - 1:
            prev_node = prev_node.next
            step += 1

        if prev_node.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        target_node = prev_node.next
        prev_node.next = target_node.next
        if target_node is self.tail:
            self.tail = prev_node
        return target_node.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    clean_code = text.strip().upper()
    if (
        len(clean_code) != 5
        or not clean_code.startswith("KH")
        or not clean_code[2:].isascii()
        or not clean_code[2:].isdigit()
    ):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head
    while current is not None:
        if current.value == clean_code:
            raise ValueError(f"Khách {clean_code} đã có trong danh sách")
        current = current.next

    return clean_code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    if isinstance(text, bool):
        raise ValueError("Vị trí phải là số nguyên")
    raw_text = str(text).strip()
    if not raw_text or not raw_text.isascii():
        raise ValueError("Vị trí phải là số nguyên")
    try:
        pos_value = int(raw_text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")

    if not (1 <= pos_value <= largest):
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos_value


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    clean_code = check_code(customers, text)
    customers.add_last(clean_code)
    return clean_code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    clean_code = check_code(customers, text)
    pos_value = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos_value - 1, clean_code)
    return clean_code, pos_value


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos_value = parse_position(position_text, total)
    removed_code = customers.remove_at(pos_value - 1)
    return removed_code, pos_value


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start_pos = parse_position(start_text, total)

    current = customers.head
    current_pos = 1
    while current is not None and current_pos < start_pos:
        current = current.next
        current_pos += 1

    rows = []
    while current is not None and len(rows) < PAGE_SIZE:
        rows.append((current_pos, current.value))
        current = current.next
        current_pos += 1
    return rows
