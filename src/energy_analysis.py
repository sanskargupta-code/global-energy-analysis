
from pathlib import Path

import pandas as pd


START_YEAR = 2000
END_YEAR = 2024

OWID_COUNTRY_CODES = {"OWID_KOS"}


def load_data(path):
    # Read the dataset and check whether the file exists.
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    return pd.read_csv(path)


def filter_countries(data):
    # Remove aggregate rows but keep Kosovo.
    if "iso_code" not in data.columns:
        raise ValueError("Country filtering needs an 'iso_code' column.")

    codes = data["iso_code"].astype("string")

    aggregate = codes.str.startswith("OWID_", na=False)
    aggregate = aggregate & ~codes.isin(OWID_COUNTRY_CODES)

    return data.loc[data["iso_code"].notna() & ~aggregate].copy()


def label_republic_of_congo(data: pd.DataFrame) -> pd.DataFrame:
    """Use an unambiguous name for the Republic of Congo (COG)."""
    if "country" not in data.columns or "iso_code" not in data.columns:
        raise ValueError("Country labeling requires 'country' and 'iso_code'.")

    labeled_data = data.copy()
    labeled_data.loc[labeled_data["iso_code"].eq("COG"), "country"] = (
        "Republic of Congo"
    )
    return labeled_data


def filter_years(data, start_year=START_YEAR, end_year=END_YEAR):
    # Keep only rows within the selected year range.
    if "year" not in data.columns:
        raise ValueError("Year filtering requires a 'year' column.")

    if start_year > end_year:
        raise ValueError("start_year must be less than or equal to end_year.")

    return data.loc[data["year"].between(start_year, end_year)].copy()


def calculate_year_on_year_growth(data, value_column, year_column="year"):
    # Calculate percentage growth compared to the previous year.
    for column in [year_column, value_column]:
        if column not in data.columns:
            raise ValueError(f"Missing column: {column}")

    if data[year_column].isna().any():
        raise ValueError("Year values cannot be missing.")

    if data[year_column].duplicated().any():
        raise ValueError("Year values must be unique.")

    if not pd.api.types.is_numeric_dtype(data[year_column]):
        raise TypeError("Year values must be numeric.")

    sorted_data = data.sort_values(year_column)

    previous_value = sorted_data[value_column].shift()
    previous_year = sorted_data[year_column].shift()

    growth = (
        sorted_data[value_column]
        .div(previous_value.where(previous_value.ne(0))) - 1
    ) * 100

    # Growth is calculated only when the previous year is consecutive.
    growth = growth.where(
        sorted_data[year_column] - previous_year == 1
    )

    return growth.reindex(data.index)


def calculate_cagr(start_value, end_value, start_year, end_year):
    # Calculate the average annual growth rate over the period.
    if start_year >= end_year:
        raise ValueError("end_year must be greater than start_year.")

    if start_value <= 0 or end_value <= 0:
        raise ValueError("CAGR requires positive start and end values.")

    years = end_year - start_year

    return ((end_value / start_value) ** (1 / years) - 1) * 100


def calculate_energy_shares(
    data, source_columns, total_column="total_energy_twh"
):
    # Calculate each energy source as a percentage of total energy.
    required = [total_column] + source_columns
    missing = [col for col in required if col not in data.columns]

    if missing:
        raise ValueError(f"Missing energy columns: {', '.join(missing)}")

    total = data[total_column].where(data[total_column] != 0)

    return data[source_columns].div(total, axis=0) * 100


def compare_period(data, columns, start_year, end_year, year_column="year"):
    # Compare values between the starting and ending years.
    if start_year >= end_year:
        raise ValueError("start_year must be less than end_year.")

    required = [year_column] + columns
    missing = [col for col in required if col not in data.columns]

    if missing:
        raise ValueError(f"Missing comparison columns: {', '.join(missing)}")

    start = data.loc[data[year_column] == start_year, columns]
    end = data.loc[data[year_column] == end_year, columns]

    if len(start) != 1:
        raise ValueError(
            f"Expected exactly one row for {start_year}; found {len(start)}."
        )

    if len(end) != 1:
        raise ValueError(
            f"Expected exactly one row for {end_year}; found {len(end)}."
        )

    start = start.iloc[0]
    end = end.iloc[0]

    missing_values = start.isna() | end.isna()

    if missing_values.any():
        missing_columns = missing_values[missing_values].index.tolist()
        raise ValueError(
            f"Missing start or end values for: {', '.join(missing_columns)}"
        )

    change = end - start
    percent_change = change.div(start.where(start != 0)) * 100

    result = pd.DataFrame({
        "start_value": start,
        "end_value": end,
        "absolute_change": change,
        "percent_change": percent_change
    })

    return result.rename_axis("measure")
