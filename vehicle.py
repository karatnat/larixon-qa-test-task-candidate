from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def fill_up(self, liters: int):
        pass

    @abstractmethod
    def drive(self, distance: float):
        pass

    @abstractmethod
    def remaining_fuel(self) -> float:
        pass

class Car(Vehicle):
    def __init__(self,consumption_per_100_km: float):
        self.consuption_per_100_km = consumption_per_100_km # расход топлива в л на 100 км
        self._fuel = 0.0 # текущий объем топлива в баке

    def fill_up(self, liters: int):
        self._fuel += liters # заправить car на указанное количество литров

    def drive(self, distance: float):
        needed = distance * self.consuption_per_100_km / 100.0 #сколько топлива нужно по формуле расхода на нужную дистанцию

        if needed > self._fuel:
            # если не хватает топлива - используем все, что есть
            used = self._fuel
            self._fuel = 0.0
        else:
            # иначе - топлива хватает - списываем нужное количество топлива
            used = needed
            self._fuel -= needed

        return used

    def remaining_fuel(self) -> float:
        return self._fuel # вернуть текущий остаток топлива в баке в л


class Track(Vehicle):
    def __init__(self, consumption_per_100_km_per_trailer: float, trailers_count: int):
        self.consumption_per_100_km_per_trailer = consumption_per_100_km_per_trailer
        self.trailers_count = trailers_count
        self._fuel = 0.0

    @property
    def total_consumption_per_100_km(self) -> float:
        return self.consumption_per_100_km_per_trailer * self.trailers_count

    def fill_up(self, liters: int):
        self._fuel += liters

    def drive(self, distance: float):
        needed = distance * self.total_consumption_per_100_km / 100.0

        if needed > self._fuel:
            used = self._fuel
            self._fuel = 0.0
        else:
            used = needed
            self._fuel -= needed

        return used

    def remaining_fuel(self) -> float:
        return self._fuel



