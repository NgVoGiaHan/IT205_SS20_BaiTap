
# 1. Refactoring Plan (Clean Code & PEP 8):
#    - Đặt tên biến/hàm rõ nghĩa theo chuẩn snake_case thay cho các biến tối nghĩa 
#      như ds, p, l cũ (ví dụ: roster_list, player_record, calculate_actual_pay).
#    - Áp dụng Single Responsibility Principle (SRP): Mỗi hàm chỉ thực hiện đúng 
#      một nghiệp vụ duy nhất (Hàm hiển thị, hàm tính lương, hàm thêm mới...).
#    - Sử dụng Docstrings để giải thích rõ ràng chức năng, input và output của hàm.
# 
# 2. Logging Strategy:
#    - Tên file log: 'roster_app.log'
#    - Định dạng log: [%Y-%m-%d %H:%M:%S,%f] - [%(levelname)s] - %(message)s
#    - Các mức độ sử dụng: INFO (Thao tác thành công), WARNING (Lỗi người dùng nhập 
#      liệu sai, trùng ID), ERROR (Lỗi hệ thống thiếu trường dữ liệu quan trọng).
# 
# 3. Phân tích hàm update_player_status(roster_list):
#    - Input: roster_list (list chứa các dict tuyển thủ).
#    - Output: Thay đổi trực tiếp (mutable) thông tin lương hoặc trạng thái tuyển thủ trong list.
#    - Exceptions: 
#      + ValueError: Khi người dùng nhập lương mới là chữ ký tự lạ hoặc nhập số âm.
#      + Bẫy lỗi bằng vòng lặp while True để bắt nhập lại cho đến khi hợp lệ.
#    - Pseudocode:
#      Đọc player_id từ bàn phím -> Tìm kiếm player trong roster_list
#      Nếu không tìm thấy -> Ghi log WARNING, in thông báo, thoát hàm
#      Nếu tìm thấy -> Hiển thị thông tin hiện tại, cho chọn: 1-Cập nhật lương, 2-Cập nhật trạng thái
#      Nếu chọn 1 -> Vòng lặp nhập lương mới -> Kiểm tra số dương -> Cập nhật -> Ghi log INFO
#      Nếu chọn 2 -> Cho chọn 1-Active hoặc 2-Benched -> Cập nhật -> Ghi log INFO
# ==============================================================================
import logging

# Cấu hình logging ghi file hệ thống
logging.basicConfig(
    filename='roster_app.log',
    filemode='a',
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S,%f',
    level=logging.INFO
)

# Khởi tạo dữ liệu đội hình ban đầu
roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player_dict):
    """Tính toán số lương thực nhận: Active 100%, Benched 50%"""
    if player_dict["status"] == "Active":
        return float(player_dict["salary"])
    elif player_dict["status"] == "Benched":
        return float(player_dict["salary"]) * 0.5
    return 0.0

def display_roster(roster_list):
    """Chức năng 1: Xem đội hình hiện tại"""
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        return
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 75)
    for player in roster_list:
        try:
            p_id = player["player_id"]
            role = player["role"]
            salary = f"{player['salary']:,}.0"
            status = player.get("status", "Unknown")
            display_name = player["name"] + (" [DỰ BỊ]" if status == "Benched" else "")
            print(f"{p_id:<8} | {display_name:<20} | {role:<15} | {salary:<12} | {status}")
        except KeyError as e:
            print(f"Lỗi: Thiếu trường {e}!")
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    """Chức năng 2: Chiêu mộ tuyển thủ mới"""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if not player_id:
        print("Mã không được trống!")
        return
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã {player_id} đã tồn tại.")
            logging.warning(f"Duplicate player ID {player_id}")
            return
    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí: ").strip()
    while True:
        try:
            salary = float(input("Nhập mức lương: ").strip())
            if salary <= 0:
                print("Lương phải là số dương!")
                continue
            break
        except ValueError:
            print("Lương phải là số!")
    roster_list.append({"player_id": player_id, "name": name, "role": role, "salary": salary, "status": "Active"})
    print(f"Thành công: Đã chiêu mộ {name}.")
    logging.info(f"Signed new player {name}")

def update_player_status(roster_list):
    """Chức năng 3: Cập nhật lương & Trạng thái"""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    target = next((p for p in roster_list if p["player_id"] == player_id), None)
    if not target:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Player {player_id} not found")
        return
    
    print("\n1. Cập nhật lương\n2. Cập nhật trạng thái")
    choice = input("Chọn (1-2): ").strip()
    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập lương mới: ").strip())
                if new_salary <= 0: raise ValueError
                target["salary"] = new_salary
                break
            except ValueError:
                print("Lương không hợp lệ!")
    elif choice == "2":
        while True:
            st = input("Chọn trạng thái (1. Active / 2. Benched): ").strip()
            if st in ["1", "2"]:
                target["status"] = "Active" if st == "1" else "Benched"
                break
            print("Chỉ chọn 1 hoặc 2!")
    print("Cập nhật thành công!")
    logging.info(f"Updated player {player_id}")

def generate_payroll_report(roster_list):
    """Chức năng 4: Báo cáo quỹ lương"""
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    total = 0.0
    for player in roster_list:
        pay = calculate_actual_pay(player)
        total += pay
        print(f"{player['player_id']}: {player['name']} - Thực nhận: {pay:,.1f}")
    print(f"Tổng quỹ lương: {total:,.1f}")
    logging.info(f"Generated payroll report. Total: {total}")

def main():
    """VÒNG LẶP MENU ĐIỀU KHIỂN CHÍNH"""
    while True:
        print("\n===== QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình | 2. Chiêu mộ | 3. Cập nhật | 4. Báo cáo lương | 5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1": display_roster(roster)
        elif choice == "2": sign_player(roster)
        elif choice == "3": update_player_status(roster)
        elif choice == "4": generate_payroll_report(roster)
        elif choice == "5":
            print("Tạm biệt huấn luyện viên!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()