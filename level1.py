"""
    Code cũ:
        print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
        name_patient = input('Nhập tên bệnh nhân: ');
        age = int(input('Mỗi bạn nhập tuổi: '));
        symptom = input('Mỗi bạn nhập triệu chứng bệnh: ');

        print(' --- PHIẾU KHÁM BỆNH --- ');
        print ('Tên bệnh nhân:', symptom);
        print('Tuổi:', name_patient);
        print ('Triệu chứng:', age);


    Phân tích lỗi:
        Luồng thực thi và nguyên nhân sai lệch:
            1. Nhập dữ liệu đúng:
                name_patient nhận giá trị "Nguyễn Văn A"
                age nhận giá trị 25 (sau khi ép kiểu int)
                symptom nhận giá trị "Đau đầu"
            2. In phiếu khám bệnh:
                Dòng print ('Tên bệnh nhân:', symptom) => in ra Tên bệnh nhân: Đau đầu
                Dòng print('Tuổi:', name_patient) => in ra Tuổi: Nguyễn Văn A
                Dòng print ('Triệu chứng:', age) => in ra Triệu chứng: 25
        
        Nguyên nhân chương trình không crash:
            Không có lỗi cú pháp
            Tất cả các biến đều đã được định nghĩa và có giá trị
            Python cho phép in bất kỳ kiểu dữ liệu nào

        Nguyên nhân lỗi logic:
            Vì đã gán nhầm thứ tự biến trong các câu lệnh print
            VD:  thay vì in name_patient cho tên, lại in symptom
"""
#Code đúng:
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Nhập tuổi: '))
symptom = input('Nhập triệu chứng bệnh: ')

print('\n--- PHIẾU KHÁM BỆNH ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)