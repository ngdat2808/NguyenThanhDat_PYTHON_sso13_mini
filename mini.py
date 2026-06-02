import datetime
parking_lot = []

while True:
    print("    HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH")
    print("1. Check-in (Đăng ký xe vào bãi)")
    print("2. Báo cáo & Hiển thị danh sách xe")
    print("3. Check-out (Đăng ký xe ra bãi)")
    print("4. Tra cứu thông tin xe theo biển số")
    print("5. Thoát chương trình")
    
    choice = input("Nhập mã số chức năng để vận hành (1-5): ").strip()
    
    # CHECK-IN
    if choice == "1":
        print("\n>>> QUY TRÌNH CHECK-IN <<<")
        
        plate_number = input("Nhập biển số xe (Plate): ").strip().upper()
        if not plate_number:
            print("[LỖI] Dữ liệu đầu vào trống!")
            continue
            
    
        is_duplicate = False
        for xe in parking_lot:
            if xe["plate_number"] == plate_number:
                is_duplicate = True
                break
                
        if is_duplicate:
            print(f"[THÔNG BÁO LỖI] Biển số {plate_number} đã tồn tại trong bãi!")
            continue

      
        print("Chọn loại xe (Type): 1. Ô tô (Car) | 2. Xe máy (Motorbike)")
        type_choice = input("Nhập lựa chọn (1-2): ").strip()
        if type_choice == "1":
            vehicle_type = "Car"
        elif type_choice == "2":
            vehicle_type = "Motorbike"
        else:
            print("[LỖI] Lựa chọn không hợp lệ!")
            continue

    
        slot_position = input("Nhập vị trí đỗ (Ví dụ: A01, B12): ").strip().upper()
        if not slot_position:
            slot_position = "CHƯA XẾP"

        vehicle_id = len(parking_lot) + 1
        entry_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        new_vehicle = {
            "id": vehicle_id,
            "plate_number": plate_number,
            "vehicle_type": vehicle_type,
            "entry_time": entry_time,
            "slot_position": slot_position,
            "status": "Parked"
        }
        

        parking_lot.append(new_vehicle)
        print(f"==> [THÀNH CÔNG] Xe ID {vehicle_id} | Biển số {plate_number} đã vào bãi.")

    # BÁO CÁO , HIỂN THỊ
    elif choice == "2":
        print("\n>>> BÁO CÁO TÌNH TRẠNG BÃI XE <<<")
        if len(parking_lot) == 0:
            print("Trạng thái bãi xe: Trống (0 phương tiện).")
            continue

        total_cars = 0
        total_motorbikes = 0
        for xe in parking_lot:
            if xe["vehicle_type"] == "Car":
                total_cars += 1
            elif xe["vehicle_type"] == "Motorbike":
                total_motorbikes += 1
        
        print(f"Tổng số xe: {len(parking_lot)} xe | (Ô tô: {total_cars} | Xe máy: {total_motorbikes})")
        print("-" * 80)
        print(f"{'ID':<5}{'Biển Số Xe':<15}{'Loại Xe':<12}{'Vị Trí Đỗ':<12}{'Thời Gian Vào':<20}{'Trạng Thái'}")
        print("-" * 80)
        
       
        for xe in parking_lot:
            print(f"{xe['id']:<5}{xe['plate_number']:<15}{xe['vehicle_type']:<12}{xe['slot_position']:<12}{xe['entry_time']:<20}{xe['status']}")
        print("-" * 80)

    #  CHECK-OUT
    elif choice == "3":
        print("\n>>> QUY TRÌNH CHECK-OUT <<<")
        if len(parking_lot) == 0:
            print("[LỖI] Bãi đỗ xe trống. Không có phương tiện để xuất bãi.")
            continue

        checkout_plate = input("Nhập biển số xe cần thanh toán xuất bãi: ").strip().upper()
        
        found_vehicle = None
        for xe in parking_lot:
            if xe["plate_number"] == checkout_plate:
                found_vehicle = xe
                break
                
        if found_vehicle != None:
            parking_lot.remove(found_vehicle)
            exit_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            print(" BIÊN LAI DỊCH VỤ " )
            print(f" Mã định danh xe (ID): {found_vehicle['id']}")
            print(f" Biển kiểm soát    : {found_vehicle['plate_number']}")
            print(f" Chủng loại xe     : {found_vehicle['vehicle_type']}")
            print(f" Thời điểm vào bãi : {found_vehicle['entry_time']}")
            print(f" Thời điểm xuất bãi: {exit_time}")
            print(f" Trạng thái xử lý  : HOÀN THÀNH CHECK-OUT")
        else:
            print(f"[LỖI HỆ THỐNG] Không tồn tại xe có biển số {checkout_plate} trong bãi.")

    #  TRA CỨU
    elif choice == "4":
        print("\n>>> TRA CỨU VỊ TRÍ PHƯƠNG TIỆN <<<")
        search_plate = input("Nhập chính xác biển số xe cần tìm: ").strip().upper()
        
        found_xe = None
        for xe in parking_lot:
            if xe["plate_number"] == search_plate:
                found_xe = xe
                break
                
        if found_xe != None:
            print(f"[KẾT QUẢ TÌM THẤY]")
            print(f" - Xe ID {found_xe['id']} ({found_xe['vehicle_type']}) đang đỗ tại vị trí: {found_xe['slot_position']}")
            print(f" - Thời gian đỗ bãi liên tục kể từ: {found_xe['entry_time']}")
        else:
            print(f"[KẾT QUẢ] Không tìm thấy xe có biển số {search_plate} trong bãi.")

    #  THOÁT
    elif choice == "5":
        print("\n[THÔNG BÁO] Hệ thống đang dừng hoạt động. Tạm biệt!")
        break
        
    else:
        print("\n[CẢNH BÁO] Mã lệnh không hợp lệ! Hãy nhập lại số từ 1 đến 5.")