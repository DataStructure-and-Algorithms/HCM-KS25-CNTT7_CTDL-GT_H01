"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("Xe 1")
    q.enqueue("Xe 2")
    q.enqueue("Xe 3")

    # Cho ô tô cuối rời hàng
    assert q.roi_hang("Xe 3") is True

    # Thêm 1 ô tô mới (kiểm tra con trỏ tail có được cập nhật đúng sau khi xóa cuối không)
    q.enqueue("Xe 4")

    # Kiểm tra thứ tự các ô tô trong hàng thông qua dequeue
    assert q.dequeue() == "Xe 1"
    assert q.dequeue() == "Xe 2"
    assert q.dequeue() == "Xe 4"


def test_roi_o_to_dau_hang():
    q = LinkedQueue()
    q.enqueue("Xe A")
    q.enqueue("Xe B")

    # Cho ô tô đầu rời hàng và kiểm tra giá trị trả về
    assert q.roi_hang("Xe A") is True

    # Kiểm tra ô tô được dequeue() tiếp theo
    assert q.dequeue() == "Xe B"
