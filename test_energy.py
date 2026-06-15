from pos_logic import calculate_energy_financials


def test_calculate_total_under_discount_threshold():
    """Ca 1: Kiểm tra tổng sản lượng tiêu thụ dưới mốc 50,000 kWh (Chiết khấu 0%)."""
    mock_devices = [
        {'id': 'M01', 'old_index': 1000, 'new_index': 5000},  # Tiêu thụ 4k
        {'id': 'M02', 'old_index': 2000, 'new_index': 8000}   # Tiêu thụ 6k
    ]
    total_con, discount_pct, final_cost = calculate_energy_financials(mock_devices)
    
    assert total_con == 10000, "Lỗi tính tổng lượng tiêu thụ"
    assert discount_pct == 0, "Lỗi tính phần trăm chiết khấu"
    assert final_cost == 30000000, "Lỗi tính tổng tiền điện"


def test_calculate_total_at_discount_threshold():
    """Ca 2: Kiểm tra tổng sản lượng tiêu thụ đạt mốc 50,000 kWh (Chiết khấu 3%)."""
    mock_devices = [
        {'id': 'M01', 'old_index': 0, 'new_index': 30000},
        {'id': 'M02', 'old_index': 0, 'new_index': 20000}
    ]
    total_con, discount_pct, final_cost = calculate_energy_financials(mock_devices)
    
    assert total_con == 50000, "Lỗi tính tổng lượng tiêu thụ biên"
    assert discount_pct == 3, "Lỗi tính phần trăm chiết khấu biên"
    assert final_cost == 145500000, "Lỗi tính tổng tiền điện biên"


if __name__ == "__main__":
    # Tự động kích hoạt chạy các hàm test khi gọi file
    print("Đang thực hiện kiểm thử tự động...")
    test_calculate_total_under_discount_threshold()
    test_calculate_total_at_discount_threshold()
    print("Unit Test: OK! Tất cả các ca kiểm thử đều chính xác.")