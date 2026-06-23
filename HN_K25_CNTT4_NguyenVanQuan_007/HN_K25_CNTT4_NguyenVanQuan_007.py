class LibraryBorrow:
    def __init__(self, record_id, reader_name, book_name, borrow_days, late_days, fine_per_day):
        self.id = record_id.strip()
        self.reader_name = " ".join(reader_name.strip().split())  
        self.book_name = " ".join(book_name.strip().split())
        self.borrow_days = borrow_days
        self.late_days = late_days
        self.fine_per_day = fine_per_day
        
        self.total_fine = 0.0
        self.fine_type = ""
        
        self.update_fine_metrics()

    def calculate_fine(self):
        match self.late_days:
            case 0:
                self.total_fine = 0.0
            case _:
                self.total_fine = float(self.late_days * self.fine_per_day)

    def classify_fine(self):
        match self.total_fine:
            case 0:
                self.fine_type = "Không phạt"
            case f if f < 50000:
                self.fine_type = "Nhẹ"
            case f if f < 200000:
                self.fine_type = "Trung bình"
            case _:
                self.fine_type = "Nặng"

    def update_fine_metrics(self):
        self.calculate_fine()
        self.classify_fine()
class LibraryBorrowManager:
    def __init__(self):
        self.borrow_records = []

    def is_id_exists(self, record_id):
        return any(r.id.lower() == record_id.strip().lower() for r in self.borrow_records)

    def add_borrow_record(self, record):
        self.borrow_records.append(record)
        print("Thêm phiếu mượn thành công!")

    def show_all(self):
        if not self.borrow_records:
            print("Danh sách phiếu mượn đang rỗng!")
            return

        print("-"*115)
        print(f"{'Mã phiếu'} | {'Họ tên bạn đọc'} | {'Tên sách'} | {'Ngày mượn'} | {'Ngày trễ'} | {'Phạt/Ngày'} | {'Tổng phạt'} | {'Mức phạt'}")
        print("-"*115)
        for r in self.borrow_records:
            print(f"{r.id} | {r.reader_name} | {r.book_name} | {r.borrow_days} | {r.late_days} | {r.fine_per_day} | {r.total_fine} | {r.fine_type}")
        print("-"*115)

    def update_borrow_record(self, record_id, new_borrow, new_late, new_fine_day):
        for r in self.borrow_records:
            if r.id.lower() == record_id.strip().lower():
                r.borrow_days = new_borrow
                r.late_days = new_late
                r.fine_per_day = new_fine_day
                r.update_fine_metrics()  
                print("Cập nhật phiếu mượn thành công!")
                return
        print("Không tìm thấy phiếu mượn cần cập nhật!")

    def delete_borrow_record(self, record_id):
        target_record = None
        for r in self.borrow_records:
            if r.id.lower() == record_id.strip().lower():
                target_record = r
                break
        
        if not target_record:
            print("Không tìm thấy phiếu mượn cần xóa!")
            return

        confirm = input("Bạn có chắc muốn xóa phiếu mượn này không? (Y/N): ").strip().lower()
        match confirm:
            case 'y' | 'yes':
                self.borrow_records.remove(target_record)
                print("Xóa phiếu mượn thành công!")
            case 'n' | 'no':
                print("Đã hủy thao tác xóa!")
            case _:
                print("Lựa chọn không hợp lệ!")

    def search_borrow_record(self, keyword):
        clean_kw = keyword.strip().lower()
        results = [r for r in self.borrow_records if clean_kw in r.reader_name.lower() or clean_kw in r.book_name.lower()]

        if not results:
            print("Không tìm thấy phiếu mượn phù hợp!")
            return

        print(f"Tìm thấy {len(results)} bản ghi trùng khớp:")
        print("-"*110)
        print(f"{'Mã phiếu'} | {'Họ tên bạn đọc'} | {'Tên sách'} | {'Ngày mượn'} | {'Ngày trễ'} | {'Phạt/Ngày'} | {'Tổng phạt'} | {'Mức phạt'}")
        print("-"*110)
        for r in results:
            print(f"{r.id:} | {r.reader_name} | {r.book_name} | {r.borrow_days} | {r.late_days} | {r.fine_per_day} | {r.total_fine} | {r.fine_type}")
        print("-"*110)

def display_menu() :
    print("================ MENU ================")
    print("1. Hiển thị danh sách phiếu mượn")
    print("2. Thêm phiếu mượn mới")
    print("3. Cập nhật phiếu mượn")
    print("4. Xóa phiếu mượn")
    print("5. Tìm kiếm phiếu mượn")
    print("6. Thoát")


def get_non_empty_string(prompt):
    while True:
        data = input(prompt).strip()
        if data:
            return data
        print("Trường thông tin không được để trống!")


def get_integer_input(prompt, min_val, max_val):
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val <= val <= max_val:
                return val
            print(f"Số lượng phải là số nguyên nằm trong khoảng từ {min_val} đến {max_val}!")
        except ValueError:
            print("Vui lòng nhập vào một số nguyên hợp lệ!")


def get_positive_float(prompt):
    while True:
        try:
            val = float(input(prompt).strip())
            if val >= 0:
                return val
            print("Số tiền phạt không được nhỏ hơn 0!")
        except ValueError:
            print(" Vui lòng nhập vào một số tiền hợp lệ!")

def main():
    manager = LibraryBorrowManager()

    manager.borrow_records.append(LibraryBorrow("PM001", "Nguyen Van An", "Lap trinh Python co ban", 30, 5, 10000))
    manager.borrow_records.append(LibraryBorrow("PM002", "Tran Thi Binh", "Python OOP nang cao", 15, 0, 5000))

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case "1":
                manager.show_all()

            case "2":
                print("THÊM PHIẾU MƯỢN MỚI")
                while True:
                    record_id = get_non_empty_string("Nhập mã phiếu mượn: ")
                    if manager.is_id_exists(record_id):
                        print(f"Mã phiếu mượn '{record_id}' đã tồn tại")
                        continue
                    break
                    
                reader_name = get_non_empty_string("Nhập họ tên bạn đọc: ")
                book_name = get_non_empty_string("Nhập tên sách: ")
                
                borrow_days = get_integer_input("Nhập số ngày đã mượn (1-365): ", 1, 365)
                while True:
                    late_days = get_integer_input("Nhập số ngày trễ hạn (0-365): ", 0, 365)
                    if late_days <= borrow_days:
                        break
                    print(f"Số ngày trễ hạn ({late_days}) không được lớn hơn số ngày đã mượn ({borrow_days})!")
                    
                fine_per_day = get_positive_float("Nhập tiền phạt mỗi ngày trễ: ")
                
                new_record = LibraryBorrow(record_id, reader_name, book_name, borrow_days, late_days, fine_per_day)
                manager.add_borrow_record(new_record)

            case "3":
                print("CẬP NHẬT PHIẾU MƯỢN")
                record_id = get_non_empty_string("Nhập mã phiếu mượn cần cập nhật: ")
                
                if not manager.is_id_exists(record_id):
                    print("Không tìm thấy phiếu mượn cần cập nhật!")
                    continue
                    
                borrow_days = get_integer_input("Nhập số ngày đã mượn mới (1-365): ", 1, 365)
                while True:
                    late_days = get_integer_input("Nhập số ngày trễ hạn mới (0-365): ", 0, 365)
                    if late_days <= borrow_days:
                        break
                    print(f"Số ngày trễ hạn ({late_days}) không được lớn hơn số ngày đã mượn ({borrow_days})!")
                    
                fine_per_day = get_positive_float("Nhập tiền phạt mỗi ngày trễ mới: ")
                manager.update_borrow_record(record_id, borrow_days, late_days, fine_per_day)

            case "4":
                print("XÓA PHIẾU MƯỢN")
                record_id = get_non_empty_string("Nhập mã phiếu mượn cần xóa: ")
                manager.delete_borrow_record(record_id)

            case "5":
                print("TÌM KIẾM PHIẾU MƯỢN")
                keyword = get_non_empty_string("Nhập từ khóa tìm kiếm: ")
                manager.search_borrow_record(keyword)

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thư viện!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 6.")


if __name__ == "__main__":
    main()