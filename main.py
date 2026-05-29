transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.split("|")

# print(parts)

student_name = parts[0].strip().title()
student_code = parts[1].strip()
price = int(parts[2].strip())
status = parts[3].strip().upper()

print(f"Học viên: {student_name}")
print(f"Khóa học: {student_code}")
print(f"Số tiền: {price:,} VND")
print(f"Trạng thái: {status}")