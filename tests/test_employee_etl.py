from src.employee_etl import remove_duplicates, validate_employee_ids


def test_validation():
    result = validate_employee_ids(
        [101, -5, None, 102]
    )

    assert result == [101, 102]


def test_duplicates():
    result = remove_duplicates(
        [101, 102, 101]
    )

    assert result == [101, 102]
