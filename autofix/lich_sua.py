"""Mục 4.3 và 4.4: danh sách lịch sửa chữa trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichSua:
    def __init__(self):
        self.ds_sua = []              # mã phiếu sửa theo thứ tự đặt trong lịch sửa chữa
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_sua(self, ma_phieu):
        self.ds_sua.append(ma_phieu)
        self._lich_su.push(("dat", ma_phieu))
        self._lam_lai = ArrayStack()

    def huy_sua(self, ma_phieu):
        if ma_phieu not in self.ds_sua:
            return False

        vi_tri = self.ds_sua.index(ma_phieu)
        self.ds_sua.pop(vi_tri)
        self._lich_su.push(("huy",ma_phieu, vi_tri))
        self._lam_lai = ArrayStack()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        ma_phieu = thao_tac[1]

        if loai == "dat":
            self.ds_sua.pop()
        elif loai == "huy":
            vi_tri = thao_tac[2]
            self.ds_sua.insert(vi_tri,ma_phieu)

        self._lam_lai.push(thao_tac)
        return ma_phieu

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        ma_phieu = thao_tac[1]

        if loai == "dat":
            self.ds_sua.append(ma_phieu)

        elif loai == "huy":
            vi_tri = thao_tac[2]
            self.ds_sua.pop(vi_tri)
            
        self._lich_su.push(thao_tac)
        return ma_phieu

