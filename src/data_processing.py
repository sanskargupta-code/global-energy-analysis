
from pathlib import Path
import pandas as pd

from src.energy_analysis import (
    START_YEAR,
    END_YEAR,
    filter_countries,
    filter_years,
    load_data
)


def preprocess_energy_data(input_path, output_dir):

    # Load the dataset
    df = load_data(input_path)
    print("Original data:", df.shape)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Select country data for 2000-2024
    df = filter_countries(df)
    df = filter_years(df, START_YEAR, END_YEAR)

    # Select the columns needed for comparison
    df = df[
        [
            "country",
            "iso_code",
            "year",
            "renewables_electricity_share_pct",
            "electricity_generation_twh",
        ]
    ].copy()

    # Rename the renewable electricity column
    df = df.rename(
        columns={"renewables_electricity_share_pct": "renewables_share_elec"},
    )

    # Convert columns to numeric values
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["renewables_share_elec"] = pd.to_numeric(
        df["renewables_share_elec"], errors="coerce"
    )
    df["electricity_generation_twh"] = pd.to_numeric(
        df["electricity_generation_twh"], errors="coerce"
    )

    # Remove rows with missing country or year information
    df = df.dropna(subset=["country", "iso_code", "year"])

    # Remove duplicate country-year records
    df = df.drop_duplicates(subset=["iso_code", "year"])

    # Sort the data
    df = df.sort_values(["country", "year"]).reset_index(drop=True)

    # Save the processed data
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "country_energy.csv"
    df.to_csv(output_path, index=False)

    print("\nProcessed data:", df.shape)
    print("Countries:", df["country"].nunique())
    print("Year range:", df["year"].min(), "-", df["year"].max())
    print("Missing renewable values:", df["renewables_share_elec"].isna().sum())
    print("Saved at:", output_path)

    return df


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parent.parent

    input_file = project_dir / "data/raw/owid_energy.csv"
    output_folder = project_dir / "data/processed"

    country_data = preprocess_energy_data(input_file, output_folder)
