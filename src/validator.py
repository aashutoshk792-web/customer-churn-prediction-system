def validate_input(
    tenure,
    monthly_charges,
    total_charges
):

    errors = []

    if tenure < 0:
        errors.append(
            "Tenure cannot be negative"
        )

    if monthly_charges < 0:
        errors.append(
            "Monthly Charges cannot be negative"
        )

    if total_charges < 0:
        errors.append(
            "Total Charges cannot be negative"
        )

    if total_charges < monthly_charges:
        errors.append(
            "Total Charges cannot be less than Monthly Charges"
        )

    return errors