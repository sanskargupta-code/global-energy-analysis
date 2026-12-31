## Introduction

This project explores global energy trends from 2000 to 2024 using the OWID Energy dataset. It looks at primary energy consumption, fossil fuels, renewable and nuclear energy, electricity generation and carbon intensity.

I used Python for data cleaning, analysis, calculations and visualisation. The project also includes country comparisons and a Spearman correlation test to study the relationship between renewable electricity share and carbon intensity.

The main goal is to understand how global energy use has changed over time.

## Project Objectives

- Analyse changes in global energy consumption.
- Compare fossil fuel, renewable and nuclear energy trends.
- Identify countries with higher renewable electricity shares.
- Compare energy consumption per person.
- Study the relationship between renewable electricity and carbon intensity.
- Check missing values and data quality.

## Research Questions

- How has global energy consumption changed between 2000 and 2024?
- How has the energy mix changed over this period?
- Which countries have the highest renewable electricity shares?
- How does energy consumption per person differ across countries?
- Is renewable electricity share related to carbon intensity?

## Dataset

The project uses the **OWID Energy dataset** from [Our World in Data](https://ourworldindata.org/energy).

- Raw file: `data/raw/owid_energy.csv`
- Processed file: `data/processed/country_energy.csv`
- Time period: 2000–2024
- Original dataset: 19,494 rows and 130 columns
- Primary energy consumption: TWh
- Carbon intensity: gCO2e/kWh

Global analysis uses `World` records, while country comparisons mainly use records with valid ISO codes. Kosovo was retained, and other OWID aggregate codes were excluded.

The processed dataset is generated using `src/data_processing.py`.

## Notebooks

The analysis is divided into five notebooks:

1. **data_exploration.ipynb** – Checks dataset structure, data types, missing values, duplicates, zero values and country-year coverage.

2. **energy_trends.ipynb** – Analyses global energy consumption, energy-source shares, yearly growth and CAGR.

3. **country_comparison.ipynb** – Compares renewable electricity shares across countries and includes a separate Republic of Congo analysis.

4. **energy_per_capita.ipynb** – Studies global and country-level energy consumption per person, including changes between 2000 and 2024.

5. **energy_and_emissions.ipynb** – Analyses electricity generation, carbon intensity and the relationship between renewable electricity share and carbon intensity using Spearman correlation.

## Python Libraries

| Library | Purpose |
|---|---|
| Pandas, NumPy | Data handling and calculations |
| Matplotlib, Seaborn | Visualisations |
| SciPy | Statistical testing |
| Statsmodels | Statistical analysis |
| Jupyter, IPython, ipykernel | Notebook environment |
| pytest | Automated testing |

## Installation

Clone the repository:

```bash
git clone https://github.com/sanskargupta-code/global-energy-analysis.git
cd global-energy-analysis
```

Create and activate a virtual environment.

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
py -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pytest
```

## Running the Project

Generate the processed dataset:

```bash
python -m src.data_processing
```

Start Jupyter:

```bash
python -m jupyter notebook
```

Run the notebooks in this order:

1. `data_exploration.ipynb`
2. `energy_trends.ipynb`
3. `country_comparison.ipynb`
4. `energy_per_capita.ipynb`
5. `energy_and_emissions.ipynb`

To run the tests:

```bash
python -m pytest -v
```

## Main Findings

- Global primary energy consumption increased from **105,981.39 TWh in 2000 to 164,494.10 TWh in 2024**, an increase of 55.21% (CAGR: 1.85%).
- Fossil fuel consumption increased by 50.93% and accounted for 82.20% of the total increase in global energy consumption.
- Renewable primary energy consumption grew by 260.33%. Its share increased from 3.52% to 8.16%, while nuclear energy consumption increased by 9.09%.
- The 2024 country comparison included 195 entities. Spearman's correlation was **-0.894**, with a p-value of approximately **4.115 × 10⁻⁶⁹**, indicating a strong negative relationship between renewable electricity share and carbon intensity.
- Year-on-year changes showed a correlation of -0.835 across 24 observations.
- Global energy consumption per person had a CAGR of 0.67%. Singapore recorded the largest absolute increase among entities with populations of at least one million.

## Limitations

- The dataset includes countries, territories, regions and historical entities.
- Missing values and differences in data coverage can affect comparisons.
- Primary energy consumption and electricity generation represent different measurements.
- Country comparisons can be influenced by population, geography and electricity system size.
- Correlation does not establish causation.

## Generative AI Use

I used generative AI tools for some help with code review, understanding statistical concepts and improving documentation. I checked the suggestions against my code and dataset before making changes and reviewed the final results myself.