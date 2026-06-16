from src.validator import validate_input


def test_valid_input():

    errors = validate_input(
        12,
        70,
        1000
    )

    assert len(errors) == 0


def test_negative_tenure():

    errors = validate_input(
        -1,
        70,
        1000
    )

    assert (
        "Tenure cannot be negative"
        in errors
    )


def test_negative_monthly_charges():

    errors = validate_input(
        12,
        -70,
        1000
    )

    assert (
        "Monthly Charges cannot be negative"
        in errors
    )


def test_negative_total_charges():

    errors = validate_input(
        12,
        70,
        -1000
    )

    assert (
        "Total Charges cannot be negative"
        in errors
    )