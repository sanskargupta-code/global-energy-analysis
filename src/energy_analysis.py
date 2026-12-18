from pathlib import Path

import pandas as pd

# 2025 has fewer reported entities, so use the last fuller year as the default end.
START_YEAR = 2000
END_YEAR = 2024

OWID_COUNTRY_CODES = {"OWID_KOS"}


def load_data(path: str | Path) -> pd.DataFrame:
    """Read the CSV at path, with a clear error if it is missing."""
    path = Path(path)
    # Point to the missing file so it is easy to correct the path.
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def filter_countries(data: pd.DataFrame) -> pd.DataFrame:
    """Keep country rows, including Kosovo's OWID-specific code."""
    if "iso_code" not in data:
        raise ValueError("Country filtering needs an 'iso_code' column.")

    # Keep Kosovo's OWID code; other OWID_-prefixed codes are aggregates.
    iso_code = data["iso_code"].astype("string")
    is_aggregate = iso_code.str.startswith("OWID_", na=False) & ~iso_code.isin(
        OWID_COUNTRY_CODES
    )
    is_country = data["iso_code"].notna() & ~is_aggregate
    return data.loc[is_country].copy()


def filter_years(
    data: pd.DataFrame,
    start_year: int = START_YEAR,
    end_year: int = END_YEAR,
) -> pd.DataFrame:
    """Return a copy containing records within an inclusive year range."""
    if "year" not in data.columns:
        raise ValueError("Year filtering requires a 'year' column.")
    if start_year > end_year:
        raise ValueError("start_year must be less than or equal to end_year.")

    # Return a copy so filtering never changes the source dataframe.
    return data.loc[data["year"].between(start_year, end_year)].copy()


def calculate_year_on_year_growth(
    data: pd.DataFrame,
    value_column: str,
    year_column: str = "year",
) -> pd.Series:
    """Return percent growth for consecutive years, sorted by year."""
    for column in (year_column, value_column):
        if column not in data:
            raise ValueError(f"Missing column: {column}")
    if data[year_column].isna().any():
        raise ValueError("Year values cannot be missing.")
    if data[year_column].duplicated().any():
        raise ValueError("Year values must be unique.")
    if not pd.api.types.is_numeric_dtype(data[year_column]):
        raise TypeError("Year values must be numeric.")

    ordered = data.sort_values(year_column)
    previous_value = ordered[value_column].shift()
    previous_year = ordered[year_column].shift()
    growth = (
        ordered[value_column].div(previous_value.where(previous_value.ne(0))) - 1
    ) * 100
    growth = growth.where(ordered[year_column].sub(previous_year).eq(1))
    return growth.reindex(data.index)


def calculate_cagr(
    start_value: float,
    end_value: float,
    start_year: int,
    end_year: int,
) -> float:
    """Return compound annual growth as a percentage."""
    if start_year >= end_year:
        raise ValueError("end_year must be greater than start_year.")
    if start_value <= 0 or end_value <= 0:
        raise ValueError("CAGR requires positive start and end values.")

    return ((end_value / start_value) ** (1 / (end_year - start_year)) - 1) * 100


def calculate_energy_shares(
    data: pd.DataFrame,
    source_columns: list[str],
    total_column: str = "total_energy_twh",
) -> pd.DataFrame:
    """Return source shares as percentages of the reported total."""
    required_columns = [total_column, *source_columns]
    missing_columns = [column for column in required_columns if column not in data]
    if missing_columns:
        raise ValueError(f"Missing energy columns: {', '.join(missing_columns)}")

    total = data[total_column].where(data[total_column].ne(0))
    return data[list(source_columns)].div(total, axis=0) * 100


def compare_period(
    data: pd.DataFrame,
    columns: list[str],
    start_year: int,
    end_year: int,
    year_column: str = "year",
) -> pd.DataFrame:
    """Compare measures at two years; zero starts have undefined percent change."""
    if start_year >= end_year:
        raise ValueError("start_year must be less than end_year.")

    required_columns = [year_column, *columns]
    missing_columns = [column for column in required_columns if column not in data]
    if missing_columns:
        raise ValueError(f"Missing comparison columns: {', '.join(missing_columns)}")

    start_rows = data.loc[data[year_column].eq(start_year), columns]
    end_rows = data.loc[data[year_column].eq(end_year), columns]
    if len(start_rows) != 1:
        raise ValueError(
            f"Expected exactly one row for {start_year}; "
            f"found {len(start_rows)}."
        )
    if len(end_rows) != 1:
        raise ValueError(
            f"Expected exactly one row for {end_year}; "
            f"found {len(end_rows)}."
        )

    start_values = start_rows.iloc[0]
    end_values = end_rows.iloc[0]
    missing_values = start_values.isna() | end_values.isna()
    if missing_values.any():
        missing_measures = missing_values.index[missing_values].tolist()
        raise ValueError(
            f"Missing start or end values for: {', '.join(missing_measures)}"
        )

    absolute_change = end_values - start_values
    percent_change = absolute_change.div(start_values.where(start_values.ne(0))) * 100
    return pd.DataFrame(
        {
            "start_value": start_values,
            "end_value": end_values,
            "absolute_change": absolute_change,
            "percent_change": percent_change,
        }
    ).rename_axis("measure")
