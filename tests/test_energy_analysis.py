import pandas as pd
import pytest

from src.energy_analysis import (
    calculate_energy_shares,
    calculate_year_on_year_growth,
    compare_period,
    filter_countries,
    filter_years,
)


def test_filter_years():
    data = pd.DataFrame({
        "year": [2000, 2005, 2010, 2015]
    })

    result = filter_years(data, 2005, 2010)

    assert result["year"].tolist() == [2005, 2010]


def test_filter_years_invalid_range():
    data = pd.DataFrame({
        "year": [2000, 2005, 2010]
    })

    with pytest.raises(ValueError):
        filter_years(data, 2010, 2000)


def test_filter_countries_keeps_kosovo_and_does_not_need_country_column():
    data = pd.DataFrame(
        {"iso_code": ["USA", "OWID_KOS", "OWID_WRL", None]}
    )

    result = filter_countries(data)

    assert result["iso_code"].tolist() == ["USA", "OWID_KOS"]


def test_year_on_year_growth_sorts_years_and_skips_gaps_and_zero_bases():
    data = pd.DataFrame(
        {
            "year": [2002, 2000, 2001, 2004, 2005],
            "energy": [120.0, 100.0, 0.0, 150.0, 180.0],
        }
    )

    growth = calculate_year_on_year_growth(data, "energy")

    assert growth.loc[2] == -100.0
    assert pd.isna(growth.loc[0])
    assert pd.isna(growth.loc[3])
    assert growth.loc[4] == pytest.approx(20.0)


def test_year_on_year_growth_rejects_duplicate_years():
    data = pd.DataFrame({"year": [2000, 2000], "energy": [10.0, 12.0]})

    with pytest.raises(ValueError, match="unique"):
        calculate_year_on_year_growth(data, "energy")


def test_compare_period_handles_zero_starts_and_checks_years_and_missing_values():
    data = pd.DataFrame(
        {
            "year": [2000, 2001],
            "energy": [0.0, 12.0],
            "missing_start": [None, 5.0],
        }
    )

    result = compare_period(data, ["energy"], 2000, 2001)
    assert result.loc["energy", "absolute_change"] == 12.0
    assert pd.isna(result.loc["energy", "percent_change"])

    with pytest.raises(ValueError, match="less than"):
        compare_period(data, ["energy"], 2001, 2000)
    with pytest.raises(ValueError, match="Missing start or end"):
        compare_period(data, ["missing_start"], 2000, 2001)


def test_energy_shares_use_the_reported_total():
    data = pd.DataFrame(
        {
            "total_energy_twh": [100.0],
            "fossil_twh": [20.0],
            "renewables_twh": [30.0],
        }
    )

    shares = calculate_energy_shares(data, ["fossil_twh", "renewables_twh"])

    assert shares.loc[0].to_dict() == {
        "fossil_twh": 20.0,
        "renewables_twh": 30.0,
    }


def test_energy_shares_are_missing_when_total_is_zero():
    data = pd.DataFrame(
        {"total_energy_twh": [0.0], "fossil_twh": [0.0]}
    )

    shares = calculate_energy_shares(data, ["fossil_twh"])

    assert pd.isna(shares.loc[0, "fossil_twh"])