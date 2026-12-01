import pytest
from device_sim import ThermostatDevice

@pytest.fixture
def device():
    return ThermostatDevice()

def test_set_normal_temp(device):
    assert device.receive_command("SET_TEMP:25") == "OK"
    assert device.receive_command("GET_TEMP") == "TEMP:25"

@pytest.mark.parametrize("temp_cmd, expected", [
    ("SET_TEMP:16", "OK"),              
    ("SET_TEMP:30", "OK"),              
    ("SET_TEMP:15", "ERROR: OUT_OF_RANGE"), 
    ("SET_TEMP:31", "ERROR: OUT_OF_RANGE"), 
])
def test_temp_boundaries(device, temp_cmd, expected):
    assert device.receive_command(temp_cmd) == expected

def test_invalid_commands(device):
    assert device.receive_command("HELLO") == "ERROR: UNKNOWN_COMMAND"
    assert device.receive_command("SET_TEMP:ABC") == "ERROR: INVALID_FORMAT"

def test_overlong_string(device):
    long_cmd = "A" * 100
    assert device.receive_command(long_cmd) == "ERROR: INVALID_COMMAND"