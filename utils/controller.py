from device_package.model import BaseDevice, ProductionRobot, ThermalSensor, HybridSmartActuator, MQTTEngineGateway, ERPReportGateway


def find_device_by_id(devices_list, device_id):
    device_id = device_id.strip().upper()

    for device in devices_list:
        if device.device_id == device_id:
            return device

    return None


def input_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print(
                    "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")
                continue

            return value

        except ValueError:
            print(
                "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")


def register_new_device(devices_list):
    print("\n--- ĐĂNG KÝ & KHỞI TẠO THIẾT BỊ IOT MỚI ---")
    print("1. Robot sản xuất")
    print("2. Cảm biến nhiệt")
    print("3. Thiết bị lai Hybrid")

    try:
        device_type = int(input("Chọn loại thiết bị: "))
    except ValueError:
        print("[Lỗi]: Loại thiết bị không hợp lệ!")
        return None

    while True:
        device_id = input("Nhập mã thiết bị: ").strip().upper()


        if find_device_by_id(devices_list, device_id) is not None:
            print("[Lỗi]: Mã thiết bị đã tồn tại!")
            continue

        break

    while True:
        device_name = input("Nhập tên thiết bị: ").strip()

        if not device_name:
            print("[Lỗi]: Tên thiết bị không được để trống!")
            continue

        break

    match device_type:
        case 1:
            completed_products = int(input_positive_number(
                "Nhập số sản phẩm đã hoàn thành: "))

            new_device = ProductionRobot(
                device_id=device_id,
                device_name=device_name,
                completed_products=completed_products
            )

        case 2:
            current_temperature = input_positive_number(
                "Nhập nhiệt độ hiện tại: ")

            new_device = ThermalSensor(
                device_id=device_id,
                device_name=device_name,
                current_temperature=current_temperature
            )

        case 3:
            completed_products = int(input_positive_number(
                "Nhập số sản phẩm đã hoàn thành: "))
            current_temperature = input_positive_number(
                "Nhập nhiệt độ hiện tại: ")

            new_device = HybridSmartActuator(
                device_id=device_id,
                device_name=device_name,
                completed_products=completed_products,
                current_temperature=current_temperature
            )

        case _:
            print("[Lỗi]: Loại thiết bị không hợp lệ!")
            return None

    devices_list.append(new_device)

    print(
        f"[Thành công]: Đã khởi tạo thiết bị {new_device.device_id} - {new_device.device_name}")
    return new_device


def display_info(current_device):
    if current_device is None:
        print("[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
        return

    print("\n--- THÔNG TIN THIẾT BỊ HIỆN TẠI ---")
    print(f"Mã thiết bị: {current_device.device_id}")
    print(f"Tên thiết bị: {current_device.device_name}")
    print(f"Nhà máy: {BaseDevice.factory_name}")
    print(f"Số giờ vận hành: {current_device.operating_hours}")

    print("\n--- THỨ TỰ KẾ THỪA MRO ---")
    for cls in current_device.__class__.__mro__:
        print(cls.__name__)


def update_performance(current_device):
    if current_device is None:
        print("[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
        return

    print("\n--- CHECK-IN GIỜ VẬN HÀNH ---")

    hours = input_positive_number("Nhập số giờ vận hành mới phát sinh: ")
    current_device.add_operating_hours(hours)

    if isinstance(current_device, ProductionRobot):
        completed_products = int(input_positive_number(
            "Nhập số sản phẩm hoàn thành mới: "))
        current_device.completed_products += completed_products

    if isinstance(current_device, ThermalSensor):
        current_temperature = input_positive_number("Nhập nhiệt độ hiện tại: ")
        current_device.current_temperature = current_temperature

    print("[Thành công]: Đã cập nhật dữ liệu vận hành.")
    current_device.track_performance()


def run_diagnostic(current_device):
    if current_device is None:
        print("[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
        return

    print("\n--- TỰ CHẨN ĐOÁN KỸ THUẬT ---")

    result = current_device.run_diagnostic()

    print(f"Kết quả chẩn đoán: {result}")

    if result != "Còn bình thường" and result is not None:
        print(
            f"Chi phí bảo trì dự kiến: {BaseDevice.base_maintenance_cost:,} VND")


def compare_and_sum_devices(devices_list, current_device):
    if current_device is None:
        print("[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
        return

    if len(devices_list) < 2:
        print("[Lỗi]: Cần ít nhất 2 thiết bị để so sánh.")
        return

    print("\n--- DANH SÁCH THIẾT BỊ ---")
    for device in devices_list:
        print(
            f"{device.device_id} | {device.device_name} | Giờ chạy: {device.operating_hours}")

    other_id = input("Nhập mã thiết bị muốn so sánh: ").strip().upper()
    other_device = find_device_by_id(devices_list, other_id)

    if other_device is None:
        print(f"[Lỗi]: Mã thiết bị {other_id} không tồn tại.")
        return

    try:
        total_hours = current_device + other_device

        print(f"\nTổng giờ vận hành của 2 thiết bị: {total_hours}")

        if current_device < other_device:
            print(
                f"{current_device.device_id} ít hao mòn hơn {other_device.device_id}")
        elif other_device < current_device:
            print(
                f"{other_device.device_id} ít hao mòn hơn {current_device.device_id}")
        else:
            print("Hai thiết bị có mức hao mòn ngang nhau.")

    except TypeError as error:
        print(error)


def export_telemetry_data(data_gateway, device_object):

    data_gateway.process_stream(device_object)


# duck Typing handle


def handle_duck_typing(current_device):
    print("--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")

    choice = int(input("""1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)
2. Đồng bộ số liệu vào hệ thống quản trị ERP
Nhập lựa chọn: 
"""))

    data_gateway = MQTTEngineGateway() if choice == 1 else ERPReportGateway()

    export_telemetry_data(data_gateway, current_device)
