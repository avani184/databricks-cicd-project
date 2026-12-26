def validate_employee_ids(employee_ids):
    return [
        emp_id
        for emp_id in employee_ids
        if isinstance(emp_id, int) and emp_id > 0
    ]


def remove_duplicates(employee_ids):
    return list(dict.fromkeys(employee_ids))


if __name__ == "__main__":
    employees = [101, 102, -5, 103, 101, None]

    valid_employees = validate_employee_ids(employees)

    cleaned_employees = remove_duplicates(valid_employees)

    print(cleaned_employees)
