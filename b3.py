students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

# Hàm 1: Tìm kiếm học viên theo mã ID 
def find_student_by_id(id, list_student):
    for i in list_student:
        if id == i["student_id"]:
            return i  # Trả về luôn dictionary học viên tìm thấy để dùng cho hàm update
    return None

# Hàm 2: Kiểm tra tính hợp lệ của điểm số 
def validate_score(score_input):
    if not score_input.isdigit():
        # Kiểm tra thêm trường hợp số thực có dấu chấm (ví dụ: 8.5)
        if "." in score_input:
            parts = score_input.split(".")
            if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                pass
            else:
                return False
        else:
            return False
            
    # Chuyển đổi sang float để kiểm tra 
    score_float = float(score_input)
    if score_float < 0 or score_float > 10:
        return False
    return True

# Hàm 3: Quyết định chuỗi xếp loại dựa trên điểm trung bình
def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

# Chức năng 1: Hiển thị danh sách học viên
def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        print("\nDanh sách học viên hiện tại:")
        for index, i in enumerate(student_list, start=1):
            print(f"{index}. Mã: {i['student_id']} | Tên: {i['name']:<15} | Toán: {i['math_score']} | Anh: {i['english_score']}")

# Chức năng 2: Thêm học viên mới 
def add_student(student_list):
    while True:
        new_student_id = input("Nhập mã hs: ").strip().upper()
        flag = 0
        
        # Gọi hàm phụ trợ để kiểm tra trùng mã học viên 
        if find_student_by_id(new_student_id, student_list) is not None:
            flag = 1
            
        if flag == 1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        elif new_student_id == "":
            print("Mã học viên không được để trống!")
            continue
        else:
            break
            
    while True:
        new_name = input("NHẬP TÊN NV MỚI: ").strip().title()
        if new_name == "":
            print("Tên học viên không được để trống!")
            continue
        else:
            break
            
    # vòng lặp nhập điểm toán
    while True:
        new_math_score = input("Nhập điểm toán: ").strip()
        if validate_score(new_math_score) == False:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        else:
            break
            
    # vòng lặp nhập điểm tiếng anh
    while True:
        new_eng_score = input("Nhập điểm tieng anh: ").strip()
        if validate_score(new_eng_score) == False:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        else:
            break

    # Thêm hs mới vào list
    student_list.append({
        "student_id": new_student_id,
        "name": new_name,
        "math_score": float(new_math_score),
        "english_score": float(new_eng_score)
    })
    print("Thêm học viên thành công!")

# Chức năng 3: Cập nhật điểm thi theo mã 
def update_score(student_list):
    while True:
        ma = input("Nhập mã học viên cần cập nhật: ").strip().upper()
        flag = find_student_by_id(ma, student_list)
        
        if flag is None:
            print(f"Không tìm thấy học viên mang mã {ma}! Yêu cầu nhập lại:")
            continue
        else:
            # Nhập và validate điểm toán mới
            while True:
                new_math = input("Nhập điểm toán mới: ").strip()
                if validate_score(new_math) == False:
                    print("Điểm không hợp lệ, yêu cầu nhập lại")
                    continue
                else:
                    break
            
            # Nhập và validate điểm tiếng anh mới
            while True:
                new_eng = input("Nhập điểm tieng anh mới: ").strip()
                if validate_score(new_eng) == False:
                    print("Điểm không hợp lệ, yêu cầu nhập lại")
                    continue
                else:
                    break
            
            # Cập nhật trực tiếp vào dữ liệu gốc
            flag["math_score"] = float(new_math)
            flag["english_score"] = float(new_eng)
            print("ĐÃ CẬP NHẬT THÀNH CÔNG")
            break

# Chức năng 4: Đánh giá học lực toàn bộ học viên
def evaluate_students(student_list):
    if not student_list:
        print("Không có học viên để đánh giá học lực.")
    else:
        print("\n===== KẾT QUẢ ĐÁNH GIÁ HỌC LỰC =====")
        for i in student_list:
            # Tính điểm trung bình môn
            average_score = (i["math_score"] + i["english_score"]) / 2
            # Gọi hàm xếp loại học lực
            rank = get_rank(average_score)
            print(f"Mã: {i['student_id']} | Tên: {i['name']:<15} | ĐTB: {average_score:.2f} | Xếp loại: {rank}")

if __name__ == '__main__':
    while True:
        print("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
        1. Hiển thị danh sách học viên
        2. Thêm học viên mới
        3. Cập nhật điểm thi theo mã học viên
        4. Đánh giá học lực của toàn bộ học viên
        5. Thoát chương trình
        """)
        
        choice = int(input("Chọn chức năng (1-5): "))
            
        match choice:
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case 1:
                display_students(students)
            case 2:
                add_student(students)
            case 3:
                update_score(students)
            case 4:
                evaluate_students(students)
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")