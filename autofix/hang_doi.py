"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng ô tô chờ sửa của gara AutoFix.

Ô tô đến trước được sửa trước. Mỗi phần tử trong hàng là mã phiếu sửa (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (ô tô sắp được sửa)
        self.tail = None    # node cuối hàng (ô tô vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("Hang doi rong")

        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        return self._size

    def roi_hang(self, value):
        prev = None
        curr = self.head
    
        while curr is not None:
            if curr.value == value:  # Lưu ý: đổi thành curr.data nếu Node dùng thuộc tính data
            # Trường hợp 1: Node cần xóa ở đầu hàng (head)
                if prev is None:
                    self.head = curr.next
            # Trường hợp 2: Node cần xóa ở giữa hoặc cuối hàng
                else:
                    prev.next = curr.next
            
            # Nếu node bị xóa là node cuối hàng (hoặc là phần tử duy nhất)
                if curr == self.tail:
                    self.tail = prev
                
                self._size -= 1
                return True
            
            prev = curr
            curr = curr.next
        
        return False
