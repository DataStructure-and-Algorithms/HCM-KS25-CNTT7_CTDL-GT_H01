"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_gio(ds_gio):
    if len(ds_gio) == 0:
        return 0
    return ds_gio[0] + tong_gio(ds_gio[1:])


def la_doi_xung(ma):
    """Mã khuyến mãi đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("AFA") trả True; la_doi_xung("AF") trả False."""
    # SUA_LOI
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
