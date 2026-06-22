from tabulate import tabulate

class Student() :
    def __init__(self,id , name ,theory_score , practice_score , assignment_score ):
        self.id = id 
        self.name = name
        self.theory_score = theory_score # diem ly thuyet 
        self.practice_score = practice_score # diem thuc hanh 
        self.assignment_score = assignment_score # diem bai tap 
        self.average_score  = 0  # diem tong ket 
        self.academic_type  = ""  # phan loai 
        
        self.calculate_average()
        self.classify_academic()

    def calculate_average(self) :
        self.average_score = (self.theory_score*0.04) + (self.practice_score*0.04) + (self.assignment_score*0.02)
        
    def classify_academic(self) :
        if self.average_score < 5 :
            self.academic_type = "Yeu"
        elif self.average_score < 6.5 :
            self.academic_type = "Trung binh"
        elif self.average_score < 8.0 :
            self.academic_type = "Kha"
        else :
            self.academic_type = "Gioi"
        


class StudentManager() :
    def __init__(self):
        self.students = []
        self.students.append(Student("HK001","Bui Duy Hoang",10,10,10))
        self.students.append(Student("HK002","Bui Thi Ngoc Hang",9,9,0))
        self.students.append(Student("HK003","Pham Cong Khai Hoan",0,0,0))
    
    def so(self,a) :
        try :
            a = float(a)
            if a < 0 :
                return True 
            if a > 10 :
                return True 
            return False
        except ValueError :
            return True
    
    def trong(self,a) :
        if a == "" :
            return True
        return False
    
    def trungid(self,a,danhsach) :
        for i in range(len(danhsach))  :
            if danhsach[i].id.lower() == a.lower() :
                return i
        return -1 
    
    def show_all(self) :
        if len(self.students) == 0 :
            print("Danh sach dang trong")
            return
        else :
            tieude = ["Mã sinh viên","Họ tên","Điểm lý thuyết","Điểm thực hành","Điểm bài tập","Điểm tổng kết","Học lực"]
            bang = []
            for i in self.students :
                dong = [i.id , i.name , i.theory_score , i.practice_score , i.assignment_score , i.average_score , i.academic_type ]
                bang.append(dong)
            print("=== DANH SACH DUOC HIEN THI ===")
            print(tabulate(bang,headers=tieude,tablefmt="fancy_grid"))
    
    def add_student(self) :
        while True : 
            ma = input("Nhap ma sinh vien moi : ").strip().upper()
            if self.trong(ma) :
                print("Khong duoc de trong")
                continue
            if self.trungid(ma,self.students) != -1 : 
                print("Ma da ton tai ! Vui long nhap lai")
                continue
            
            while True : 
                ten = input("Nhap ho ten sinh vien moi : ").strip().title()
                if self.trong(ten) :
                    print("Khong duoc de trong")
                    continue
                break 

            while True :
                lythuyet = input("Nhap diem ly thuyet : ").strip()
                if self.trong(lythuyet) :
                    print("Khong duoc de trong : ")
                    continue
                if self.so(lythuyet) :
                    print("Khong dung dinh dang ! Vui long nhap lai")
                    continue
                break 
            
            while True :
                thuchanh = input("Nhap diem thuc hanh : ").strip()
                if self.trong(thuchanh) :
                    print("Khong duoc de trong : ")
                    continue
                if self.so(thuchanh) :
                    print("Khong dung dinh dang ! Vui long nhap lai")
                    continue
                break 
            
            while True :
                baitap = input("Nhap diem bai tap : ").strip()
                if self.trong(baitap) :
                    print("Khong duoc de trong : ")
                    continue
                if self.so(baitap) :
                    print("Khong dung dinh dang ! Vui long nhap lai")
                    continue
                break 

            lythuyet = float(lythuyet)
            thuchanh = float(thuchanh)
            baitap = float(baitap)


            new = Student(ma , ten , lythuyet , thuchanh , baitap)
            Student.calculate_average(new)
            Student.classify_academic(new)
            self.students.append(new)
            return
    
    def update_student(self) :
         while True : 
            ma = input("Nhap ma sinh vien can cap nhat : ").strip().upper()
            if self.trong(ma) :
                print("Khong duoc de trong")
                continue
            if self.trungid(ma,self.students) != -1 : 
                a = self.trungid(ma,self.students) 
                i = (self.students)[a]
            
                while True :
                    lythuyet = input("Nhap diem ly thuyet : ").strip()
                    if self.trong(lythuyet) :
                        print("Khong duoc de trong : ")
                        continue
                    if self.so(lythuyet) :
                        print("Khong dung dinh dang ! Vui long nhap lai")
                        continue
                    i.theory_score = float(lythuyet)
                    break 
                
                while True :
                    thuchanh = input("Nhap diem thuc hanh : ").strip()
                    if self.trong(thuchanh) :
                        print("Khong duoc de trong : ")
                        continue
                    if self.so(thuchanh) :
                        print("Khong dung dinh dang ! Vui long nhap lai")
                        continue
                    i.practice_score = float(thuchanh)
                    break 
                
                while True :
                    baitap = input("Nhap diem bai tap : ").strip()
                    if self.trong(baitap) :
                        print("Khong duoc de trong : ")
                        continue
                    if self.so(baitap) :
                        print("Khong dung dinh dang ! Vui long nhap lai")
                        continue
                    i.assignment_score = float(baitap)
                    break 
                lythuyet = float(lythuyet)
                thuchanh = float(thuchanh)
                baitap = float(baitap)
                Student.calculate_average(i)
                Student.classify_academic(i)
                print(" Cập nhật điểm sinh viên thành công!")
                return
            else : 
                print("Không tìm thấy sinh viên cần cập nhật!")
                return

    def delete_student(self) :
        while True : 
            ma = input("Nhap ma sinh vien can xoa : ").strip().upper()
            if self.trong(ma) :
                print("Khong duoc de trong")
                continue
            if self.trungid(ma,self.students) != -1 : 
                a = self.trungid(ma,self.students) 
                while True :
                    chon = input("Ban co that su muon xoa sinh vien (Y/N) : ").strip().upper()
                    match chon :
                        case "Y" :
                            self.students.pop(a) 
                            print(f"Da xoa thanh cong sinh vin ma so : {ma}")
                            return
                        case "N" :
                            print("Da thuc hien khong xoa")
                            return
                        case _:
                            print("Lua chon khong hop le ! Vui long nhap lai")
            else :
                print("Khong tim thay sinh vien can xoa")
                return
    
    def search_student(self) :
        while True :
            ten = input("Nhap ten sinh vien can tim : ").strip().title()
            if self.trong(ten) :
                print("Khong duoc de trong")
                continue
            tieude = ["Mã sinh viên","Họ tên","Điểm lý thuyết","Điểm thực hành","Điểm bài tập","Điểm tổng kết","Học lực"]
            bang = []
            for i in self.students :
                if ten.lower() in i.name.lower() :
                    dong = [i.id , i.name , i.theory_score , i.practice_score , i.assignment_score , i.average_score , i.academic_type ]
                    bang.append(dong)
            print(tabulate(bang,headers=tieude,tablefmt="fancy_grid"))
            return
  
    
def show_menu() :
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

def main() :
    quanly = StudentManager()
    while True :
        show_menu() 
        choice = input("Nhập lựa chọn của bạn : ")
        match choice :
            case "1" :
                quanly.show_all()
            case "2" :
                quanly.add_student()
            case "3" :
                quanly.update_student()
            case "4" :
                quanly.delete_student()
            case "5" :
                quanly.search_student()
            case "6" :
                print("KET THUC CHUONG TRINH")
                break
            case _:
                print("Lua chon khong hop le ! Vui long nhap lai")
        

if __name__ ==  "__main__" :
    main()




        
