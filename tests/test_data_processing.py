
import pandas as pd
import pytest

from src.data_processing import preprocess_energy_data


def _row(country, iso_code, year, share=50.0, generation=10.0):
    return {
        "country": country,
        "iso_code": iso_code,
        "year": year,
        "renewables_electricity_share_pct": share,
        "electricity_generation_twh": generation,
    }


def _write_source(path, rows):
    pd.DataFrame(rows).to_csv(path, index=False)
    return path


def test_preprocess_filters_renames_and_saves_csv(tmp_path):
    input_path = _write_source(
        tmp_path / "energy.csv",
        [
            _row("India", "IND", 2000, share=15.0),
            _row("USA", "USA", 2024, share=20.0),
            _row("India", "IND", 2025, share=18.0),
            _row("World", "OWID_WRL", 2024),
            _row("Kosovo", "OWID_KOS", 2024),
        ],
    )
    output_dir = tmp_path / "processed"

    result = preprocess_energy_data(input_path, output_dir)

    assert set(zip(result["iso_code"], result["year"])) == {
        ("IND", 2000),
        ("USA", 2024),
        ("OWID_KOS", 2024),
    }
    assert "renewables_share_elec" in result
    assert "renewables_electricity_share_pct" not in result
    assert "electricity_generation_twh" in result

    output_path = output_dir / "country_energy.csv"
    saved_data = pd.read_csv(output_path)
    pd.testing.assert_frame_equal(saved_data, result, check_dtype=False)


def test_preprocess_rejects_duplicate_country_year_rows(tmp_path):
    input_path = _write_source(
        tmp_path / "energy.csv",
        [
            _row("USA", "USA", 2024, share=20.0),
            _row("USA", "USA", 2024, share=25.0),
        ],
    )

    with pytest.raises(ValueError, match="duplicate country-year"):
        preprocess_energy_data(input_path, tmp_path / "processed")


def test_preprocess_lists_missing_columns(tmp_path):
    input_path = tmp_path / "energy.csv"
    pd.DataFrame(
        {
            "country": ["USA"],
            "iso_code": ["USA"],
            "year": [2024],
            "renewables_electricity_share_pct": [20.0],
        }
    ).to_csv(input_path, index=False)

    with pytest.raises(
        ValueError,
        match="Missing required columns: electricity_generation_twh",
    ):
        preprocess_energy_data(input_path, tmp_path / "processed")
