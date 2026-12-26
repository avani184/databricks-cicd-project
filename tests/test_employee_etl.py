from src.employee_etl import (
    validate_employee_ids,
    remove_duplicates
)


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
