from app import add_numbers, validate_requirement


def test_add_numbers():
    assert add_numbers(10, 20) == 30


def test_validate_requirement():
    requirement = {"description": "Verify login"}
    assert validate_requirement(requirement) is True


def test_invalid_requirement():
    requirement = {}
    assert validate_requirement(requirement) is False