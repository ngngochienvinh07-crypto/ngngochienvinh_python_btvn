# câu 1
your_name = input("mời nhập tên của bạn")

print("xin chào", your_name)

# câu 2
number_int = 10
number_float = 5.5
text_str = "Hello Python"
is_learning = True

print("Giá trị:", number_int)
print("Kiểu dữ liệu:", type(number_int))

print("Giá trị:", number_float)
print("Kiểu dữ liệu:", type(number_float))

print("Giá trị:", text_str)
print("Kiểu dữ liệu:", type(text_str))

print("Giá trị:", is_learning)
print("Kiểu dữ liệu:", type(is_learning))

# câu 3
number_float = float(input("Nhập một số thập phân: "))

number_int = int(number_float)

print("Số nguyên sau khi chuyển đổi là:", number_int)

# câu 4
number_str = input("Nhập một chuỗi số thập phân: ")

number_float = float(number_str)

print("Số thực sau khi chuyển đổi là:", number_float)

# câu 5
number_str = input("Nhập một chuỗi số: ")

number_int = int(number_str)

number_bool = bool(number_int)

print("Giá trị boolean sau khi chuyển đổi là:", number_bool)

# câu 6
number_str = input("Nhập một số thập phân: ")

number_float = float(number_str)

rounded_number = round(number_float)

number_int = int(rounded_number)

print("Số sau khi làm tròn và chuyển thành số nguyên:", number_int)