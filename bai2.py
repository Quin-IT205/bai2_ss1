print('---HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN---');
name_patient = input('Nhập tên bệnh nhân: ');
weight = float(input('Nhập cân nặng bệnh nhân: '));

print('---KIỂM TRA DỮ LIỆU LƯU TRỮ---');
print('Bệnh nhân: ', name_patient);
print('Cân nặng đã nhập: ', weight);

# Trưởng nhóm IT viết thrrm dòng này để kiểm tra dữ liệu của cân nặng
print('CẢNH BÁO - Kiểu dữ liệu đang lưu là : ', type(weight))

#  Phân tích lỗi
#  hàm input dùng để nhập dữ liệu được nhập từ bàn phím do người dùng nhập, kiểu dữ liệu của hàm input là string, đó cũng là lý do tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi