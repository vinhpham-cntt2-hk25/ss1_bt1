# Giả sử hàm hiển thị định nghĩa là: def in_phieu(ho_ten, tuoi, trieu_chung):
# Nhưng lúc gọi hàm lại truyền sai thứ tự:
in_phieu(trieu_chung, ho_ten, tuoi) 

# Hoặc sai thứ tự trong f-string:
print(f"Họ tên bệnh nhân: {trieu_chung}")
print(f"Tuổi: {ho_ten}")
print(f"Triệu chứng: {tuoi}")