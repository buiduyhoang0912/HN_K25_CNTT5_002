from tabulate import tabulate

class Student():
    def __init__(self, id, name, theory_score, practice_score, assignment_score):
        self.id = id 
        self.name = name
        self.theory_score = theory_score 
        self.practice_score = practice_score 
        self.assignment_score = assignment_score 
        self.average_score  = 0  
        self.academic_type  = ""  
        
        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        self.average_score = round((self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2), 2)
        
    def classify_academic(self):
        if self.average_score < 5:
            self.academic_type = "Yếu"
        elif self.average_score < 6.5:
            self.academic_type = "Trung bình"
        elif self.academic_type < 8.0:
            self.academic_type = "Khá"
        else:
            self.academic_type = "Giỏi"
        


class StudentManager():
    def __init__(self):
        self.students = []
        self.students.append(Student("HK001", "Bùi Duy Hoàng", 10, 10, 10))
        self.students.append(Student("HK002", "Bùi Thị Ngọc Hằng", 9, 9, 0))
        self.students.append(Student("HK003", "Phạm Công Khải Hoàn", 0, 0, 0))
    
    def so(self, a):
        try:
            a = float(a)
            if a < 0:
                return True 
            if a > 10:
                return True 
            return False
        except ValueError:
            return True
    
    def trong(self, a):
        if a == "":
            return True
        return False
    
    def trungid(self, a, danhsach):
        for i in range(len(danhsach)):
            if danhsach[i].id.lower() == a.lower():
                return i
        return -1 
    
    def show_all(self):
        if len(self.students) == 0:
            print("Danh sách sinh viên đang rỗng!")
            return
        else:
            tieude = ["Mã sinh viên", "Họ tên", "Điểm lý thuyết", "Điểm thực hành", "Điểm bài tập", "Điểm tổng kết", "Học lực"]
            bang = []
            for i in self.students:
                dong = [i.id, i.name, i.theory_score, i.practice_score, i.assignment_score, i.average_score, i.academic_type]
                bang.append(dong)
            print(tabulate(bang, headers=tieude, tablefmt="fancy_grid"))
    
    def add_student(self):
        while True: 
            ma = input("Nhập mã sinh viên mới : ").strip().upper()
            if self.trong(ma):
                print("Mã sinh viên không được rỗng")
                continue
            if self.trungid(ma, self.students) != -1: 
                print("Mã đã tồn tại ! Vui lòng nhập lại")
                continue
            break
            
        while True: 
            ten = input("Nhập họ tên sinh viên mới : ").strip().title()
            if self.trong(ten):
                print("Họ tên sinh viên không được rỗng")
                continue
            break 

        while True:
            lythuyet = input("Nhập điểm lý thuyết : ").strip()
            if self.trong(lythuyet):
                print("Không được để trống : ")
                continue
            if self.so(lythuyet):
                print("Không đúng định dạng ! Vui lòng nhập lại")
                continue
            break 
            
        while True:
            thuchanh = input("Nhập điểm thực hành : ").strip()
            if self.trong(thuchanh):
                print("Không được để trống : ")
                continue
            if self.so(thuchanh):
                print("Không đúng định dạng ! Vui lòng nhập lại")
                continue
            break 
            
        while True:
            baitap = input("Nhập điểm bài tập : ").strip()
            if self.trong(baitap):
                print("Không được để trống : ")
                continue
            if self.so(baitap):
                print("Không đúng định dạng ! Vui lòng nhập lại")
                continue
            break 

        lythuyet = float(lythuyet)
        thuchanh = float(thuchanh)
        baitap = float(baitap)

        new = Student(ma, ten, lythuyet, thuchanh, baitap)
        self.students.append(new)
        print("Thêm sinh viên thành công!")
        return
    
    def update_student(self):
         while True: 
            ma = input("Nhập mã sinh viên cần cập nhật : ").strip().upper()
            if self.trong(ma):
                print("Không được để trống")
                continue
            
            a = self.trungid(ma, self.students)
            if a != -1: 
                i = (self.students)[a]
            
                while True:
                    lythuyet = input("Nhập điểm lý thuyết : ").strip()
                    if self.trong(lythuyet):
                        print("Không được để trống : ")
                        continue
                    if self.so(lythuyet):
                        print("Không đúng định dạng ! Vui lòng nhập lại")
                        continue
                    i.theory_score = float(lythuyet)
                    break 
                
                while True:
                    thuchanh = input("Nhập điểm thực hành : ").strip()
                    if self.trong(thuchanh):
                        print("Không được để trống : ")
                        continue
                    if self.so(thuchanh):
                        print("Không đúng định dạng ! Vui lòng nhập lại")
                        continue
                    i.practice_score = float(thuchanh)
                    break 
                
                while True:
                    baitap = input("Nhập điểm bài tập : ").strip()
                    if self.trong(baitap):
                        print("Không được để trống : ")
                        continue
                    if self.so(baitap):
                        print("Không đúng định dạng ! Vui lòng nhập lại")
                        continue
                    i.assignment_score = float(baitap)
                    break 

                i.calculate_average()
                i.classify_academic()
                print("Cập nhật điểm sinh viên thành công!")
                return
            else: 
                print("Không tìm thấy sinh viên cần cập nhật!")
                return

    def delete_student(self):
        while True: 
            ma = input("Nhập mã sinh viên cần xóa : ").strip().upper()
            if self.trong(ma):
                print("Không được để trống")
                continue
            
            a = self.trungid(ma, self.students)
            if a != -1: 
                while True:
                    chon = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().upper()
                    match chon:
                        case "Y":
                            self.students.pop(a) 
                            print("Xóa sinh viên thành công!")
                            return
                        case "N":
                            print("Đã hủy thao tác xóa!")
                            return
                        case _:
                            print("Lựa chọn không hợp lệ")
            else:
                print("Không tìm thấy sinh viên cần xóa!")
                return
    
    def search_student(self):
        while True:
            ten = input("Nhập từ khóa tìm kiếm: ").strip()
            if self.trong(ten):
                print("Không được để trống")
                continue
            
            tieude = ["Mã sinh viên", "Họ tên", "Điểm lý thuyết", "Điểm thực hành", "Điểm bài tập", "Điểm tổng kết", "Học lực"]
            bang = []
            for i in self.students:
                if ten.lower() in i.name.lower():
                    dong = [i.id, i.name, i.theory_score, i.practice_score, i.assignment_score, i.average_score, i.academic_type]
                    bang.append(dong)
            
            if len(bang) == 0:
                print("Không tìm thấy sinh viên phù hợp!")
            else:
                print(tabulate(bang, headers=tieude, tablefmt="fancy_grid"))
            return

    
def show_menu():
    print(
"""
================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
=====================================
"""
    )

def main():
    quanly = StudentManager()
    while True:
        show_menu() 
        choice = input("Nhập lựa chọn của bạn : ")
        match choice:
            case "1":
                quanly.show_all()
            case "2":
                quanly.add_student()
            case "3":
                quanly.update_student()
            case "4":
                quanly.delete_student()
            case "5":
                quanly.search_student()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
                break
            case _:
                print("Lua chon khong hop le ! Vui long nhap lai")
        

if __name__ == "__main__":
    main()
