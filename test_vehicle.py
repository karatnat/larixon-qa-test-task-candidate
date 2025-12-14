import pytest
from vehicle import Car, Track
from asphalt_road import AsphaltRoad


# Car tests

class TestCarFuelAndDrive:
    def test_car_default_state(self):
        car = Car(10)
        assert car.remaining_fuel() == 0  # проверка остатка топлива 0

    def test_car_fill_up_basic(self):
        # F1: 0 -> +50
        car = Car(7)
        car.fill_up(50)
        assert car.remaining_fuel() == 50  # проверка, что отображается корректное значение топлива, на которое осуществили заправку

    def test_car_fill_up_multiple(self):
        # F2: 20 -> +30 -> 50
        car = Car(7)
        car.fill_up(20)
        car.fill_up(30)
        assert car.remaining_fuel() == 50  # проверка корректного отображения общего количества топлива при нескольких заправках

    def test_car_fill_up_zero(self):
        # F3: +0 не меняет уровень
        car = Car(7)
        car.fill_up(50)
        car.fill_up(0)
        assert car.remaining_fuel() == 50 # проверка заправки на 0 литров - что состояние бака не изменяется

    def test_car_drive_zero_distance(self):
        # C1: 50 л, 10 л/100км, 0 км
        car = Car(10)
        car.fill_up(50)
        used = car.drive(0)
        assert used == pytest.approx(0.0) #проверка, что было потрачено 0л топлива
        assert car.remaining_fuel() == pytest.approx(50.0) # проверка, что остаток топлива равно тому, что заправили

    def test_car_drive_enough_fuel(self):
        # C2: хватает с запасом
        car = Car(10)
        car.fill_up(50)
        used = car.drive(200)  # нужно 20 л
        assert used == pytest.approx(20.0) # проверка, что использовано 20 л для 200 км
        assert car.remaining_fuel() == pytest.approx(30.0) # проверка, что после поездки осталось корректное количество топлива - 50 - 20= 30л

    def test_car_drive_not_enough_fuel(self):
        # C3: не хватает топлива, тратим всё
        car = Car(10)
        car.fill_up(20)
        used = car.drive(300)  # нужно 30 л, есть 20
        assert used == pytest.approx(20.0) # проверка, что использовано только то количество литров, что было заправлено - 20л
        assert car.remaining_fuel() == pytest.approx(0.0) # проверка, что остаток топлива стал равным 0л

    def test_car_drive_with_empty_tank(self):
        # C5: пустой бак
        car = Car(10)
        used = car.drive(100)
        assert used == pytest.approx(0.0) # проверка, что использовано 0л на поездку
        assert car.remaining_fuel() == pytest.approx(0.0) # проверка, что остаток в баке такой же как и был в начале - 0л

    def test_car_drive_500km_7l_per_100(self):
        # C6: сценарий из задания
        car = Car(7)
        car.fill_up(80)
        used = car.drive(500)  # 500 * 7 / 100 = 35
        assert used == pytest.approx(35.0)
        assert car.remaining_fuel() == pytest.approx(45.0)


# Track tests

class TestTrackConsumption:
    def test_track_total_consumption_one_trailer(self):
        # T1
        track = Track(15, 1)
        assert track.total_consumption_per_100_km == pytest.approx(15.0) # проверка, что для 1 трейлера корректно считается расход на 100 км

    def test_track_total_consumption_two_trailers(self):
        # T2
        track = Track(15, 2)
        assert track.total_consumption_per_100_km == pytest.approx(30.0) # проверка, что для 2 трейлеров корректно считается расход на 100 км

    def test_track_total_consumption_three_trailers(self):
        # T3
        track = Track(15, 3)
        assert track.total_consumption_per_100_km == pytest.approx(45.0) # проверка, что для 3 трейлеров корректно считается расход на 100 км


class TestTrackFuelAndDrive:
    def test_track_default_state(self):
        track = Track(15, 2)
        assert track.remaining_fuel() == 0  # проверка остатка топлива 0

    def test_track_fill_up_basic(self):
        track = Track(15, 2)
        track.fill_up(100)
        assert track.remaining_fuel() == 100   # проверка, что отображается корректное значение топлива, на которое осуществили заправку

    def test_track_fill_up_multiple(self):
        track = Track(15, 2)
        track.fill_up(40)
        track.fill_up(60)
        assert track.remaining_fuel() == 100  # проверка, что отображается корректное значение топлива при осуществлении нескольких заправок

    def test_track_drive_zero_distance(self):
        # TD1: 30 л/100км, 100 л, 0 км
        track = Track(15, 2)  # 30 л/100км
        track.fill_up(100)
        used = track.drive(0)
        assert used == pytest.approx(0.0)  # проверка, что израсходовано 0 л на 0 км
        assert track.remaining_fuel() == pytest.approx(100.0)  # проверка, что количество топлива в баке не изменилось и равно заправленному

    def test_track_drive_enough_fuel(self):
        # TD2: хватает с запасом
        track = Track(15, 2)  # 30 л/100км
        track.fill_up(150)
        used = track.drive(200)  # нужно 60 л
        assert used == pytest.approx(60.0) # проверка, что было израсходовано столько топливо, сколько хватило на указанную дистанцию
        assert track.remaining_fuel() == pytest.approx(90.0)  # проверка, что количество топлива в баке уменьшилось на количество, потраченное на указанную дистанцию

    def test_track_drive_not_enough_fuel(self):
        # TD3: не хватает топлива, тратим всё
        track = Track(15, 3)  # 45 л/100км
        track.fill_up(20)
        used = track.drive(100)  # нужно 45 л, есть 20
        assert used == pytest.approx(20.0) # проверка, что тратится все топливо в баке
        assert track.remaining_fuel() == pytest.approx(0.0) # проверка, что в баке пусто - 0л

    def test_track_drive_500km_two_trailers(self):
        # TD4: сценарий из задания
        track = Track(15, 2)  # 30 л/100км
        track.fill_up(250)
        used = track.drive(500)  # 500 * 30 / 100 = 150
        assert used == pytest.approx(150.0)
        assert track.remaining_fuel() == pytest.approx(100.0)


# AsphaltRoad tests

class TestAsphaltRoad:
    def test_add_and_fill_up_single_car(self):
        road = AsphaltRoad()
        car = Car(7)

        road.add_vehicle(car)
        road.fill_up(car, liters=50)

        assert car.remaining_fuel() == pytest.approx(50.0) # проверка заправки car на указанное число

    def test_fill_up_car_and_track_independently(self):
        road = AsphaltRoad()
        car = Car(7)
        track = Track(15, 2)

        road.add_vehicle(car)
        road.add_vehicle(track)

        road.fill_up(car, liters=50)
        road.fill_up(track, liters=100)

        assert car.remaining_fuel() == pytest.approx(50.0)  #проверка независимость заправки car и track
        assert track.remaining_fuel() == pytest.approx(100.0)

    def test_drive_car_does_not_affect_track(self):
        road = AsphaltRoad()
        car = Car(10)
        track = Track(15, 2)

        road.add_vehicle(car)
        road.add_vehicle(track)

        road.fill_up(car, liters=50)
        road.fill_up(track, liters=100)

        road.drive(car, distance=200)  # car тратит 20 л

        assert car.remaining_fuel() == pytest.approx(30.0)
        # track не должен измениться
        assert track.remaining_fuel() == pytest.approx(100.0)

    def test_drive_track_does_not_affect_car(self):
        road = AsphaltRoad()
        car = Car(10)
        track = Track(15, 2)  # 30 л/100км

        road.add_vehicle(car)
        road.add_vehicle(track)

        road.fill_up(car, liters=50)
        road.fill_up(track, liters=150)

        road.drive(track, distance=200)  # track тратит 60 л

        assert track.remaining_fuel() == pytest.approx(90.0)
        # car не должен измениться
        assert car.remaining_fuel() == pytest.approx(50.0)

