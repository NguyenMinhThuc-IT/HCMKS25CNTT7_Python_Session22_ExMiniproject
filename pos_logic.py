import logging

# Cấu hình log đẩy trực tiếp ra Terminal xen kẽ CLI
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def find_device_by_id(devices: list, device_id: str) -> dict:
    """Tìm kiếm thiết bị trong danh sách theo ID."""
    for device in devices:
        if device['id'] == device_id:
            return device
    return None


def update_device_indices(
    devices: list, device_id: str, old_idx: int, new_idx: int
) -> list:
    """Cập nhật trực tiếp chỉ số điện tiêu thụ của một thiết bị."""
    device = find_device_by_id(devices, device_id)
    if device:
        device['old_index'] = old_idx
        device['new_index'] = new_idx
    return devices


def activate_overload_status(devices: list, device_id: str) -> str:
    """Kiểm tra điều kiện tiêu thụ và kích hoạt trạng thái Overload."""
    device = find_device_by_id(devices, device_id)
    if not device:
        return "ERR-E01"  # Không tìm thấy mã thiết bị

    current_usage = device['new_index'] - device['old_index']
    
    if device['status'] == 'Overload':
        return "ERR-E04"  # Thiết bị đã quá tải từ trước

    if current_usage > 5000:
        device['status'] = 'Overload'
        logging.warning(
            f"ALERT - Device {device_id} is OVERLOAD! "
            f"Usage: {current_usage} kWh."
        )
        return "SUCCESS"
    
    return "NORMAL"


def calculate_energy_financials(devices: list) -> tuple:
    """Tính toán tổng năng lượng tiêu thụ, tỷ lệ chiết khấu và tổng tài chính."""
    base_price = 3000
    total_consumption = 0

    for device in devices:
        total_consumption += (device['new_index'] - device['old_index'])

    if total_consumption >= 50000:
        discount_percentage = 3
    else:
        discount_percentage = 0

    raw_cost = total_consumption * base_price
    discount_amount = raw_cost * (discount_percentage / 100)
    final_cost = int(raw_cost - discount_amount)

    return (total_consumption, discount_percentage, final_cost)