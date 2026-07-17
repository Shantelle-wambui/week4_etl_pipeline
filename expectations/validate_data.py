import great_expectations as ge


def validate_data(df):
    """
    first i Validate the cleaned operational dataset.
    Returns True if all checks pass.
    """

    # convert the pandas DataFrame into a Great Expectations DataFrame
    ge_df = ge.from_pandas(df)

    # rule 1:timestamp should not be null
    ge_df.expect_column_values_to_not_be_null("timestamp")

    # rule 2:zone should not be null
    ge_df.expect_column_values_to_not_be_null("Zone")

    # rule 3:pressure must be greater than 0
    ge_df.expect_column_values_to_be_between(
        "Pressure_PSI",
        min_value=0,
        strict_min=True
    )

    # rule 4:temperature must be below 100
    ge_df.expect_column_values_to_be_between(
        "Temperature_C",
        max_value=100,
        strict_max=True
    )

    # rule 5:flow Rate must be greater than 0
    ge_df.expect_column_values_to_be_between(
        "Flow_Rate_LPM",
        min_value=0,
        strict_min=True
    )

    # then run all expectations
    results = ge_df.validate()

    return results["success"]