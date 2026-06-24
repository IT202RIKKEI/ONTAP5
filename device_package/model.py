# module quản lí các class
from __future__ import annotations
from abc import ABC, abstractmethod


class BaseDevice(ABC):

    # class method
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    def __init__(self, device_id: str, device_name: str, **kwargs):

        super().__init__(**kwargs)

        self.device_id = device_id
        self.device_name = device_name
        self.__operating_hours = 0

    # getter
    @property
    def operating_hours(self) -> int:
        return self.__operating_hours
    
    def add_operating_hours(self, hours):
        self.__operating_hours += hours

    @abstractmethod
    def track_performance(self):
        pass

    @abstractmethod
    def run_diagnostic(self):
        pass

    # toán tử nạp chồng

    def __add__(self, other: BaseDevice):
        return self.__operating_hours + other.__operating_hours

    def __lt__(self, other: BaseDevice):
        return self.__operating_hours < other.__operating_hours

    # class method
    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost

# class con


class ProductionRobot(BaseDevice):

    def __init__(self, completed_products: int, **kwargs):
        super().__init__(**kwargs)

        self.completed_products = completed_products

    # method overRiding

    def track_performance(self) -> float:
        try:
            total_performance = self.completed_products / \
                (self.operating_hours * 50)
        except ZeroDivisionError:
            total_performance = self.completed_products

        print(f"Tổng hiệu suất: {total_performance}")
        return total_performance

    def run_diagnostic(self):

        if self.completed_products > 10000:
            return "cảnh báo cần bảo dưỡng cơ khí"

#


class ThermalSensor(BaseDevice):

    def __init__(self, current_temperature: float, **kwargs):
        super().__init__(**kwargs)

        self.current_temperature = current_temperature
        self.safety_threshold = 80

    def track_performance(self):

        if self.current_temperature > self.safety_threshold:
            print(
                f"Mức độ chênh lệch nhiệt độ: {self.safety_threshold - self.current_temperature} độ C")
            return self.safety_threshold - self.current_temperature

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            return "Cấp 1"
        else:
            return "Còn bình thường"

# đa kế thừa


class HybridSmartActuator(ProductionRobot, ThermalSensor):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

    # method overRiding
    def track_performance(self):

        # logic tổng hợp
        total_performance = ProductionRobot.track_performance(self)

        temp_diff = ThermalSensor.track_performance(self)

        print(f"Hiệu suất tổng hợp là : {total_performance}")
        print(f"nhiệt độ chênh lệch là : {temp_diff}")
        return total_performance, temp_diff

    def run_diagnostic(self):

        reason = ProductionRobot.run_diagnostic(self)

        level = ThermalSensor.run_diagnostic(self)

        return reason, level



# duck typing
class MQTTEngineGateway:

    def process_stream(self, device):

        print("ĐANG SỬ DỤNG CỔNG MQTTEngineGateway")


class ERPReportGateway:

    def process_stream(self, device):

        print("ĐANG SỬ DỤNG CỔNG ERPReportGateway")
