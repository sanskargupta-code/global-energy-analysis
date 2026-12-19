
import pandas as pd
import pytest

from src.data_processing import preprocess_energy_data


def make_row(country, code, year, share=50.0, generation=10.0):
    return {
        "country": country,
        "iso_code": code,
        "year": year,
        "renewables_electricity_share_pct": share,
        "electricity_generation_twh": generation
    }


def save_data(path, rows):
    pd.DataFrame(rows).to_csv(path, index=False)
    return path


def test_preprocessing(tmp_path):
    input_file = save_data(
        tmp_path / "energy.csv",
        [
            make_row("India", "IND", 2000, 15.0),
            make_row("USA", "USA", 2024, 20.0),
            make_row("India", "IND", 2025, 18.0),
            make_row("World", "OWID_WRL", 2024),
            make_row("Kosovo", "OWID_KOS", 2024),
            make_row("Congo", "COG", 2024)
        ]
    )

    output_folder = tmp_path / "processed"

    result = preprocess_energy_data(input_file, output_folder)

    expected = {
        ("IND", 2000),
        ("USA", 2024),
        ("OWID_KOS", 2024),
        ("COG", 2024)
    }

    actual = set(zip(result["iso_code"], result["year"]))
    assert actual == expected

    assert "renewables_share_elec" in result.columns
    assert "renewables_electricity_share_pct" not in result.columns
    assert "electricity_generation_twh" in result.columns
    assert result.loc[result["iso_code"].eq("COG"), "country"].iloc[0] == (
        "Republic of Congo"
    )

    output_file = output_folder / "country_energy.csv"
    saved_data = pd.read_csv(output_file)

    pd.testing.assert_frame_equal(
        saved_data, result, check_dtype=False
    )


def test_duplicate_rows(tmp_path):
    input_file = save_data(
        tmp_path / "energy.csv",
        [
            make_row("USA", "USA", 2024, 20.0),
            make_row("USA", "USA", 2024, 25.0)
        ]
    )

    with pytest.raises(ValueError, match="duplicate country-year"):
        preprocess_energy_data(input_file, tmp_path / "processed")


def test_missing_column(tmp_path):
    input_file = tmp_path / "energy.csv"

    pd.DataFrame({
        "country": ["USA"],
        "iso_code": ["USA"],
        "year": [2024],
        "renewables_electricity_share_pct": [20.0]
    }).to_csv(input_file, index=False)

    with pytest.raises(
        ValueError,
        match="Missing required columns: electricity_generation_twh"
    ):
        preprocess_energy_data(input_file, tmp_path / "processed")
