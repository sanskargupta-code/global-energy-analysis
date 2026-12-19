
from pathlib import Path
import pandas as pd

from src.energy_analysis import (
    END_YEAR,
    START_YEAR,
    filter_countries,
    filter_years,
    label_republic_of_congo,
    load_data,
)


def preprocess_energy_data(
    input_path: str | Path,
    output_dir: str | Path,
) -> pd.DataFrame:
    """Prepare the OWID data for country comparisons and save the result."""
    df = load_data(input_path)
    print("Original data:", df.shape)

    source_columns = [
        "country",
        "iso_code",
        "year",
        "renewables_electricity_share_pct",
        "electricity_generation_twh",
    ]
    missing_columns = [column for column in source_columns if column not in df]
    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    df = label_republic_of_congo(df)
    df = filter_countries(df)
    df = filter_years(df, START_YEAR, END_YEAR)
    df = df[source_columns].rename(
        columns={"renewables_electricity_share_pct": "renewables_share_elec"}
    )
    df = df.copy()

    df = df.dropna(subset=["year"])

    # Reject ambiguous country-year keys instead of keeping an arbitrary row.
    duplicate_count = df.duplicated(subset=["iso_code", "year"]).sum()
    if duplicate_count > 0:
        raise ValueError(
            f"Found {duplicate_count} duplicate country-year records."
        )

    df = df.sort_values(["country", "year"]).reset_index(drop=True)

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "country_energy.csv"
    df.to_csv(output_path, index=False)

    print("\nProcessed data:", df.shape)
    print("Countries:", df["country"].nunique())
    print("Year range:", df["year"].min(), "-", df["year"].max())
    print("Missing renewable values:", df["renewables_share_elec"].isna().sum())

    return df


def main() -> None:
    project_dir = Path(__file__).resolve().parent.parent

    input_path = project_dir / "data/raw/owid_energy.csv"
    output_dir = project_dir / "data/processed"

    preprocess_energy_data(input_path, output_dir)
    output_path = output_dir / "country_energy.csv"
    print("Saved at:", output_path.relative_to(project_dir))


if __name__ == "__main__":
    main()
