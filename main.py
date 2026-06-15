import logging
from pos_logic import (
    find_device_by_id,
    update_device_indices,
    activate_overload_status,
    calculate_energy_financials
)


def show_devices(devices: list) -> None:
    """Hiển thị danh sách thiết bị dưới dạng bảng căn lề."""
    if not devices:
        print("\n--- DANH SÁCH THIẾT BỊ TRỐNG ---")
        print("Không có thiết bị nào trong hệ thống hiện tại.")
        return

    print("\n" + "="*72)
    print(
        f"{'Mã Tbi':<8} | {'Vị trí xưởng':<20} | "
        f"{'Chỉ số cũ':<10} | {'Chỉ số mới':<10} | {'Trạng thái'}"
    )
    print("-" * 72)
    for dev in devices:
        print(
            f"{dev['id']:<8} | {dev['location']:<20} | "
            f"{dev['old_index']:<10} | {dev['new_index']:<10} | {dev['status']}"
        )
    print("="*72)


def handle_update_indices(devices: list) -> list:
    """Thu thập số liệu chỉ số điện và bẫy lỗi nhập liệu."""
    print("\n--- CẬP NHẬT CHỈ SỐ TIÊU HAO ---")
    device_id = input("Nhập mã thiết bị cần cập nhật: ").strip().upper()
    
    device = find_device_by_id(devices, device_id)
    if not device:
        print(f"Lỗi [ERR-E01]: Mã thiết bị '{device_id}' không tồn tại!")
        return devices

    while True:
        try:
            old_idx = int(input("Nhập chỉ số điện cũ (kWh): "))
            if old_idx < 0:
                print("Lỗi: Chỉ số phải lớn hơn hoặc bằng 0!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")

    while True:
        try:
            new_idx = int(input("Nhập chỉ số điện mới (kWh): "))
            if new_idx < 0:
                print("Lỗi: Chỉ số phải lớn hơn hoặc bằng 0!")
                continue
            if new_idx < old_idx:
                print("Lỗi [ERR-E02]: Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")

    devices = update_device_indices(devices, device_id, old_idx, new_idx)
    print(f"Cập nhật thành công chỉ số cho thiết bị {device_id}.")
    return devices


def handle_check_overload(devices: list) -> None:
    """Kiểm tra và kích hoạt cảnh báo Overload."""
    print("\n--- KÍCH HOẠT CẢNH BÁO QUÁ TẢI ---")
    device_id = input("Nhập mã thiết bị cần duyệt: ").strip().upper()
    
    result = activate_overload_status(devices, device_id)
    
    if result == "ERR-E01":
        print(f"Lỗi [ERR-E01]: Không tìm thấy mã thiết bị '{device_id}'.")
    elif result == "ERR-E04":
        print(f"Lỗi [ERR-E04]: Thiết bị {device_id} đã ở trạng thái Overload từ trước!")
    elif result == "SUCCESS":
        print(f"Hệ thống: Đã kích hoạt trạng thái OVERLOAD cho thiết bị {device_id}!")
    else:
        print(f"Hệ thống: Thiết bị {device_id} vẫn vận hành ở ngưỡng an toàn.")


def handle_display_financials(devices: list) -> None:
    """Tiếp nhận dữ liệu bộ Tuple từ hàm lõi và hiển thị."""
    print("\n--- TỔNG HỢP NĂNG LƯỢNG & TÀI CHÍNH TOÀN NHÀ MÁY ---")
    total_con, discount_pct, final_cost = calculate_energy_financials(devices)
    print(f"1. Tổng lượng điện năng tiêu thụ:  {total_con:,} kWh")
    print(f"2. Tỷ lệ chiết khấu áp dụng:      {discount_pct}%")
    print(f"3. Tổng tiền điện sau chiết khấu: {final_cost:,} VND")


def main() -> None:
    """Luồng điều phối chính (main)."""
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("\n========== SMART ENERGY MONITOR ==========")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_devices(devices)
        elif choice == "2":
            devices = handle_update_indices(devices)
        elif choice == "3":
            handle_check_overload(devices)
        elif choice == "4":
            handle_display_financials(devices)
        elif choice == "5":
            print("\nĐã ngắt kết nối hệ thống. Tạm biệt!")
            logging.info("System shutdown.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()