from device_package.model import BaseDevice, HybridSmartActuator, ProductionRobot, ThermalSensor
from utils import controller as ctrl


def main():
    devices_list = []
    current_device = None

    while True:
        try:
            choice = int(input("""
==== RIKKEI SMART FACTORY IOT SIMULATOR ====
1. Đăng ký & Khởi tạo thiết bị IoT mới
2. Xem thông tin thiết bị & Thứ tự kế thừa (MRO)
3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất (Đa hình)
4. Thực thi quy trình tự chẩn đoán kỹ thuật (Diagnostic)
5. Cộng gộp thời gian tải & So sánh hao mòn (Operator Overloading)
6. Xuất dữ liệu vận hành ra Cổng ngoài vi (Duck Typing)
7. Thoát chương trình
============================================
Chọn chức năng (1-7): """))

            match choice:
                case 1:
                    current_device = ctrl.register_new_device(devices_list)
                    if current_device is not None:
                        print("Đã cập nhật current_device thành thiết bị vừa tạo!")
                case 2:
                    ctrl.display_info(current_device)

                case 3:
                    ctrl.update_performance(current_device)
                case 4:
                    ctrl.run_diagnostic(current_device)

                case 5:
                    ctrl.compare_and_sum_devices(devices_list, current_device)

                case 6:
                    ctrl.handle_duck_typing(current_device)

                case 7:
                    print("Thoát chương trình. Hẹn gặp lại!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 7!")

        except ValueError:
            print("Vui lòng nhập số từ 1 đến 7!")


if __name__ == "__main__":
    main()
