so_nhan_vien = int(input("Nhập số lượng nhân viên: "))
for i in range(1, so_nhan_vien + 1):
    print(f"\nNhân viên {i}")
    ten = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm: "))
    if so_ngay_lam < 0 or so_ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue
    if so_ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue
    print(f"{ten}:")
    for j in range(so_ngay_lam):
        print("*", end="")
    print()
    if so_ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")