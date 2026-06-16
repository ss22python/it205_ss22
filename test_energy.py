from energy import calculate_energy_financials


def test_empty_devices_list():
    devices = []

    result = calculate_energy_financials(devices)

    assert result == (0, 0, 0)


def test_financials_with_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 50000,
            "status": "Normal"
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (50000, 3, 145500000)


def test_financials_no_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 10000,
            "status": "Normal"
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (10000, 0, 30000000)