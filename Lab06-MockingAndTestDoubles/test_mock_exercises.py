from unittest.mock import Mock, call
import pytest


# Exercise 1: Basic Mock usage and call verification
def test_ex1_basic_mock_calls():
    notifier = Mock()

    notifier.send("alice@example.com", "Hello")
    notifier.send("bob@example.com", "Reminder")

    notifier.send.assert_called()
    assert notifier.send.call_count == 2
    notifier.send.assert_called_with("bob@example.com", "Reminder")
    notifier.send.assert_has_calls([
        call("alice@example.com", "Hello"),
        call("bob@example.com", "Reminder"),
    ])

    unused = Mock()
    unused.send.assert_not_called()


# Exercise 2: Configuring return_value
def test_ex2_return_value():
    weather_api = Mock()
    weather_api.get_temperature.return_value = 30

    assert weather_api.get_temperature("Bangkok") == 30
    assert weather_api.get_temperature("Chiang Mai") == 30
    assert weather_api.get_temperature.call_count == 2

    single_use = Mock(return_value="ok")
    assert single_use() == "ok"
    single_use.assert_called_once()


# Exercise 3: side_effect raising an exception
def test_ex3_side_effect_exception():
    payment_api = Mock()
    payment_api.charge.side_effect = ConnectionError("Gateway timeout")

    with pytest.raises(ConnectionError, match="Gateway timeout"):
        payment_api.charge(500, "THB")

    payment_api.charge.assert_called_once_with(500, "THB")


# Exercise 4: side_effect with a list (sequential values)
def test_ex4_side_effect_list():
    dice = Mock()
    dice.roll.side_effect = [1, 4, 6]

    results = [dice.roll(), dice.roll(), dice.roll()]
    assert results == [1, 4, 6]
    assert dice.roll.call_count == 3

    with pytest.raises(StopIteration):
        dice.roll()


# Exercise 5: side_effect with a function (dynamic behavior)
def test_ex5_side_effect_function():
    def fake_lookup(city: str) -> int:
        temps = {"Bangkok": 34, "Chiang Mai": 25}
        if city not in temps:
            raise KeyError(f"Unknown city: {city}")
        return temps[city]

    weather_api = Mock()
    weather_api.get_temperature.side_effect = fake_lookup

    assert weather_api.get_temperature("Bangkok") == 34
    assert weather_api.get_temperature("Chiang Mai") == 25
    with pytest.raises(KeyError, match="Unknown city: Phuket"):
        weather_api.get_temperature("Phuket")

    assert weather_api.get_temperature.call_count == 3


# Exercise 6: Comparing return_value vs side_effect
def test_ex6_compare_return_value_vs_side_effect():
    # return_value repeats the same value on every call
    constant_mock = Mock(return_value=10)
    assert [constant_mock(), constant_mock(), constant_mock()] == [10, 10, 10]

    # side_effect overrides return_value when both are set
    priority_mock = Mock(return_value=10, side_effect=[20, 30])
    assert priority_mock() == 20
    assert priority_mock() == 30

    # A side_effect callable computes each return value and overrides return_value
    callable_mock = Mock(return_value="fallback", side_effect=lambda x: x * 2)
    assert callable_mock(5) == 10
    assert callable_mock(7) == 14