# Tuple product_info ban đầu có: 4 phần tử
# Phần tử "SP001" đang nằm ở: index 0
# dòng sau lấy sai mã sản phẩm vì : Index 1 chứa giá trị "Áo polo nam" Mã sản phẩm "SP001" nằm ở index 0.
# "Áo polo nam" nằm ở index 1
# dòng product_name = product_info[2] lấy sai tên sản phẩm vì :Index 2 chứa "Size L", Tên sản phẩm "Áo polo nam" nằm ở index 1
# dòng product_length = product_info.length() lỗi vì : Trong Python, tuple không có phương thức length().
# Muốn đếm số phần tử trong tuple, cần dùng hàm: len()
# dòng product_info[3] = 279000 không hợp lệ vì : product_info là tuple, sau khi tạo các phần tử bên trong không thể thay đổi trực tiếp
# Tuple Không cho phép sửa trực tiếp
# Muốn cập nhật giá bán từ 299000 thành 279000 cần : tạo tuple mới


product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)