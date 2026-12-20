from software.prediction import predict_conflict
from software.speed_advisory import stopping_distance, advisory_speed

def vehicle(speed, distance, length):
    return {
        "speed": speed / 3.6,
        "distance": distance,
        "length": length
    }

def test_high_risk():
    car = vehicle(80, 60, 4)
    tractor = vehicle(12, 6, 6)

    assert predict_conflict(car, tractor)["risk"] == "HIGH"

def test_moderate_risk():
    car = vehicle(80, 60, 4)
    tractor = vehicle(12, 14, 6)

    assert predict_conflict(car, tractor)["risk"] == "MODERATE"

def test_low_risk():
    car = vehicle(80, 60, 4)
    tractor = vehicle(12, 30, 6)

    assert predict_conflict(car, tractor)["risk"] == "LOW"

def test_reduced_speed():
    car = vehicle(30, 60, 4)
    tractor = vehicle(12, 6, 6)

    assert predict_conflict(car, tractor)["risk"] == "LOW"

def test_wet_stopping_distance():
    speed = 80 / 3.6

    assert stopping_distance(speed, 0.4) > stopping_distance(speed, 0.7)

def test_weather_advisory():
    assert advisory_speed(55, 0.4) < advisory_speed(55, 0.7)

def test_high_speed_stopping_distance():
    assert stopping_distance(30, 0.7) > stopping_distance(10, 0.7)

def test_zero_available_distance():
    assert advisory_speed(0, 0.7) == 0