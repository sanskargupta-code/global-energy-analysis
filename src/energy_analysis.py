from pathlib import Path
import pandas as pd

START_YEAR = 2000
END_YEAR = 2024


def load_data(path: str | Path) -> pd.DataFrame:
    """Read the CSV at path, with a clear error if it is missing."""
    path = Path(path)
    # The path in the exception is handy when the notebook is opened elsewhere.
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def filter_countries(data: pd.DataFrame) -> pd.DataFrame:
    """Keep ISO-coded countries and exclude aggregate series."""
    if "country" not in data or "iso_code" not in data:
        raise ValueError("Country filtering needs 'country' and 'iso_code' columns.")

    # Leave aggregate codes to the regional analysis; ISO codes give us real countries.
    iso_code = data["iso_code"].astype("string")
    is_country = data["iso_code"].notna() & ~iso_code.str.startswith("OWID_", na=False)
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

    # Use .copy() here, since the next steps should not change the source frame.
    return data.loc[data["year"].between(start_year, end_year)].copy()
