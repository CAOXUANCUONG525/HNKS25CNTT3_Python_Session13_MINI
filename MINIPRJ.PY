
BIKE_FEE = 5000      
CAR_FEE = 20000       

parking_lot = []
next_id = 1 

while True:
    print("=== HỆ THỐNG QUẢN LÝ BÃI XE THÔNG MINH ===")
    print("1. Check-in (Nhận xe vào)")
    print("2. Báo cáo tồn kho (Danh sách xe)")
    print("3. Tìm kiếm xe theo biển số")
    print("4. Check-out (Trả xe & Tính phí)")
    print("5. Thoát chương trình")
    
    choice_input = input("Chọn chức năng (1-5): ").strip()
    if not choice_input.isdigit():
        print("\n[ERR-01]: Lựa chọn không hợp lệ! Vui lòng nhập số nguyên từ 1 đến 5.")
        continue
    
    choice = int(choice_input)

    match choice:
        case 1:
            print("\n--- CHỨC NĂNG: CHECK-IN ---")
            
            # 1. Nhập và validate biển số xe
            is_duplicate = False
            while True:
                plate = input("Nhập biển số xe: ").strip().upper()
                if not plate:
                    print("[ERR-02]: Biển số xe không được để trống!")
                    continue
                for car in parking_lot:
                    if car['plate'] == plate:
                        is_duplicate = True
                        break
                
                if is_duplicate:
                    print(f"[ERR-03]: Biển số {plate} đã tồn tại trong bãi xe!")
                break
            
            if is_duplicate:
                continue 

            while True:
                type_input = input("Chọn loại xe (1: Xe máy, 2: Ô tô): ").strip()
                if not type_input.isdigit():
                    print("[ERR-01]: Sai kiểu dữ liệu! Vui lòng nhập số 1 hoặc 2.")
                    continue
                
                vehicle_type = int(type_input)
                if vehicle_type not in [1, 2]:
                    print("[ERR-02]: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô)!")
                    continue
                break

            while True:
                entry_input = input("Nhập giờ vào bãi (0-23): ").strip()
                if not entry_input.isdigit():
                    print("[ERR-01]: Sai kiểu dữ liệu! Giờ vào phải là một số nguyên dương.")
                    continue
                
                entry_time = int(entry_input)
                if not (0 <= entry_time <= 23):
                    print("[ERR-02]: Giờ vào phải nằm trong khoảng từ 0 đến 23!")
                    continue
                break
            new_car = {
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }
            parking_lot.append(new_car)
            print(f"\n[SUCCESS]: Check-in thành công! Đã cấp ID: {next_id}")
            next_id += 1
        case 2:
            print("\n--- BÁO CÁO TỒN KHO ---")
            if len(parking_lot) == 0:
                print("[Thông báo: Bãi xe hiện đang trống!]")
            else:
                # Định dạng f-string hiển thị bảng chuẩn SRS
                print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào':<8}")
                print("-" * 46)
                for car in parking_lot:
                    type_str = "Xe máy" if car['type'] == 1 else "Ô tô"
                    print(f"{car['id']:<5} | {car['plate']:<15} | {type_str:<10} | {car['entry_time']:<8}")
                print(f"-> Tổng số xe hiện tại: {len(parking_lot)}")

        case 3:
            print("\n--- TÌM KIẾM XE ---")
            search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
            if not search_plate:
                print("[ERR-02]: Vui lòng nhập biển số để tìm kiếm!")
                continue

            # Tìm kiếm xe theo biển số
            found_car = None
            for car in parking_lot:
                if car['plate'] == search_plate:
                    found_car = car
                    break
            
            if found_car is not None:
                print(f"Thông tin chi tiết: {found_car}")
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thông!")

        case 4:
            print("\n--- CHỨC NĂNG: CHECK-OUT ---")
            checkout_plate = input("Nhập biển số xe cần ra: ").strip().upper()
            if not checkout_plate:
                print("[ERR-02]: Vui lòng nhập biển số xe!")
                continue

            target_car = None
            for car in parking_lot:
                if car['plate'] == checkout_plate:
                    target_car = car
                    break

            if target_car is None:
                print(f"[ERR-04]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
                continue

            while True:
                exit_input = input(f"Nhập giờ ra (Giờ vào là {target_car['entry_time']}h): ").strip()
                if not exit_input.isdigit():
                    print("[ERR-01]: Sai kiểu dữ liệu! Giờ ra phải là một số nguyên dương.")
                    continue
                
                exit_time = int(exit_input)
                if not (0 <= exit_time <= 23):
                    print("[ERR-02]: Giờ ra phải nằm trong khoảng từ 0 đến 23!")
                    continue
                if exit_time < target_car['entry_time']:
                    print("[ERR-05]: Lỗi logic! Giờ ra không được nhỏ hơn giờ vào. Vui lòng nhập lại!")
                    continue
                break

            duration = exit_time - target_car['entry_time']
            if duration == 0: 
                duration = 1  
                
    
            base_fee = BIKE_FEE if target_car['type'] == 1 else CAR_FEE
            total_fee = duration * base_fee

            print("   HOÁ ĐƠN THANH TOÁN")
            print(f"Biển số: {target_car['plate']}")
            print(f"Loại xe: {'Xe máy' if target_car['type'] == 1 else 'Ô tô'}")
            print(f"Thời gian gửi: {duration} giờ ({target_car['entry_time']}h -> {exit_time}h)")
            print(f"Thành tiền: {total_fee:,} VNĐ")

            parking_lot.remove(target_car)
            print("[SUCCESS]: Xe đã rời bãi và xóa dữ liệu thành công.")

        case 5:
            print("\n[INFO]: Đang đóng hệ thống Smart Parking. Hẹn gặp lại!")
            break
        case _:
            print("\n[ERR-01]: Lựa chọn nằm ngoài danh mục (1-5). Vui lòng chọn lại.")