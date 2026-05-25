transaction = " nguyEN vAn a | PYTHON-01 | 15000060 | paid "

# transaction.strip()

# parts = transaction.split("-")

# student_name = parts[0].title()
# course_code = parts [1]
# amount = parts[2]
# status = parts[3].upper()

# print( "Học viên:", student_name)
# print( "Khoa học:", course_code)
# print( "Số tiền:", amount, "VND")
# print( "Trạng thái:", status)

#(1) Phân tích lỗi
# transaction.split("-") là sai vì chuỗi giao dịch thực tế được phân tách bằng ký tự "|", không phải "-".
# được phân tách bằng ký tự "|", nên khi sử dụng split("-") sẽ không tách được chuỗi thành các phần đúng, dẫn đến việc parts chỉ có một phần duy nhất chứa toàn bộ chuỗi gốc, thay vì 4 phần như mong đợi.
# transaction.split("-") là sai vì chuỗi giao dịch thực tế được phân tách bằng ký tự "|", không phải "-". Do đó, khi sử dụng split("-"), chuỗi sẽ không được tách thành các phần đúng, dẫn đến việc parts chỉ có một phần duy nhất chứa toàn bộ chuỗi gốc, thay vì 4 phần như mong đợi.
# vì dữ liệu trong parts bị lệch, phần student_name sẽ chứa toàn bộ chuỗi gốc, còn course_code, amount và status sẽ không có giá trị nào, dẫn đến lỗi khi cố gắng truy cập các phần này.
# .strip() cần được áp dụng cho từng phần sau khi split() để loại bỏ các khoảng trắng thừa ở đầu và cuối của mỗi phần. Nếu không sử dụng .strip(), các phần có thể chứa khoảng trắng không mong muốn, dẫn đến việc hiển thị hoặc xử lý dữ liệu không chính xác. Ví dụ, student_name có thể chứa khoảng trắng ở đầu hoặc cuối, làm cho việc hiển thị tên học viên trở nên lộn xộn. Tương tự, course_code, amount và status cũng có thể bị ảnh hưởng bởi khoảng trắng th
# Việc chuyển amount từ chuỗi sang số trước khi định dạng tiền là cần thiết để đảm bảo rằng giá trị được xử lý như một số thực sự, cho phép thực hiện các phép toán số học nếu cần thiết và đảm bảo rằng định dạng tiền được áp dụng chính xác. Nếu amount vẫn ở dạng chuỗi, việc định dạng tiền có thể không hoạt động đúng cách, và các phép toán số học sẽ không thể thực hiện được, dẫn đến lỗi hoặc kết quả không mong muốn. Chuyển đổi sang số giúp đảm bảo tính chính xác và hiệu quả trong việc xử lý dữ liệu tài chính.

#(2) Sửa lỗi
transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khoa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)