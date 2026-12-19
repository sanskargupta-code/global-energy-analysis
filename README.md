# Global Energy Trends Analysis

## About the Project
In this project, students will investigate global changes in energy use over time. It is based on data from [Our World in Data (OWID)](https://ourworldindata.org/energy) to explore energy trends around the world from 2000 to 2024.

Primary energy consumption and contribution of fossil fuels, renewable energy and nuclear energy are the primary focus. The project also examines the trend of renewable electricity adoption by country, energy usage per capita and the connection of renewable electricity to carbon intensity.

The goal is to comprehend historical changes in energy use, not to predict future energy consumption, by analysing and visualising data.

## Dataset

The data for this dataset comes from the Our World in Data Energy section.

**Source:** https://ourworldindata.org/energy

The original csv file is located in data/raw/owid_energy.csv.

The size of the dataset: 19,494 rows and 130 columns, when seen.
- Main analysis period: 2000–2024.
- Global energy analysis is performed in terawatt-hours (TWh) of energy.

This dataset includes data for countries, regions and global aggregates. It contains indicators on levels of primary energy, generation of electricity, energy sources, per-capita energy use and emissions.

The project uses the `World` aggregate for global analysis instead of adding together country records. Comparisons by country/territory are done with country/territory codes.

The structure of the project and the notebooks.

### 1. `data_exploration.ipynb`

The main analysis is conducted in this notebook, which is used to learn about the dataset first.

It covers:

- Checking the number of rows, columns and entities in the dataset.
- Validating country code in ISO format and determining if records are part of an aggregate.
- Identifying repeating rows and country-year combinations.
Reviewing coverage across years, including 2025 (where there is lower coverage).
- Finding missing and zero values of selected energy indicators.
- Generate a heatmap of missing data over the years.
- Summarising data and comparing the distributions of some variables.

Data from this notebook were used to determine the data to be prepared for the rest of the work. No changes are made to the original CSV during exploration.

Plots are saved in `plots/01_data_exploration/`.

### 2. `energy_trends.ipynb`

This notebook is an analysis of primary energy consumption across the world from 2000 to 2024.

It covers:

- Total global primary energy consumption (TPPEC) changes.
Comparing the consumption of fossil fuels, renewable and nuclear energy.
- Working out the percentage contribution of each energy source.
- Analysing year-on-year growth.
- Computing compound annual growth rate (CAGR).
- Measuring the contribution of fossil fuels to the overall increase in energy consumption.
- Discussing the main findings and limitations.

For this analysis, the `World` aggregate is used to eliminate "double counting" of country and regional records.

Plots are saved in `plots/02_energy_trends/`.

### 3. `country_comparison.ipynb`

This notebook offers a comparison of the percentage of electricity produced from renewable energy use by countries and territories.

It is based on the pre-prepared file data/processed/country_energy.csv.

Run this notebook from the repository root, after creating the processed file.

```bash
python -m src.data_processing
```

This analysis covers comparisons between the countries, as well as the share of renewable electricity in the total electricity supply during the chosen time period.

Plots will be stored in the folder `plots/03_country_comparison/`.

### 4. `energy_per_capita.ipynb`

This notebook examines energy use per capita (total_energy_per_capita_kwh indicator in original OWID dataset).

It examines:

- Per capita energy consumption changes in the world.
- Nations with the biggest energy consumption per capita.
- Changes between 2000 and 2024.
- Energy use per capita by country.

Analysis employs raw csv, and treats zeros as suitable missing data.

Plots are stored in the `plots/04_energy_per_capita/`.

### 5. `energy_and_emissions.ipynb`

This is an exploration of the link between energy use and renewable electricity and carbon intensity.

It includes:

- Variation in global electricity carbon intensity and energy use.
- Energy use relative to carbon intensity.
Analyzing the correlation between Renewable Electricity Share and Carbon Intensity.
Comparing countries in terms of renewable electricity share and carbon intensity.
- Relationship between selected energy indicators (Correlation analysis).

Care must be taken with the interpretation of the results, as correlation does not imply causation.

Plots are saved in `plots/05_energy_and_emissions/`.

## Main Findings

The energy analysis results for the world region for the year 2000-2024 were obtained as follows:

- Global primary energy consumption increased from **105,981.39 TWh in 2000** to **164,494.10 TWh in 2024**, an increase of **55.21%**.
Fossil Fuel energy consumption rose by **50.93%**.
The consumption of renewable energy grew by 260.33%, but from a very low base.
There was a rise of 9.09% in the use of nuclear energy.
Total Primary energy consumption growth rate has been **1.85% CAGR**.
Over this period, the absolute increase in total primary energy consumption has been represented by fossil fuels (**82.20%** of the total increase).

As seen in these results, the amount of renewable energy increased significantly, while the fossil fuel-based energy consumption remained the dominant share of the increase in primary energy demand.

## Limitations

There are a few limitations to consider when interpreting the results:

Countries, regions, historical geographical entities (hge) and aggregate records are included in the dataset. Not all entities are country-specific.
The records are coded according to ISO codes for comparisons at country level and according to the aggregate `World` for global analysis.
Caution must be exercised in interpreting missing values and zeros. A zero is not necessarily indicating the absence of data but also it can be a true reported value.
Primary energy consumption is not equal to electricity generation and final energy consumption. These measures should not be used as alternatives.
There is variation in the representation of the energy sources due to the use of different energy accounting methods.
Comparisons across indicators and years may be impacted due to varying data coverage.
Events like 2009 and 2020 may be linked to major global events but it cannot be determined that these events have been responsible for changes.
Correlation cannot indicate cause and effect.

## Requirements

The project uses Python and the following packages:

- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `ipython`
- `jupyter`

File and path operations also use the standard library of Python.

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd global-energy-analysis
```

### 2. Install and set up a virtual environment (optional)

On macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install packages required.

```bash
pip install pandas numpy matplotlib seaborn ipython jupyter pytest
```

### 4. Check the dataset

Make sure the OWID CSV file is available at:

```text
data/raw/owid_energy.csv
```

### 5. Create processed country data

From the root of the repository execute this command:

```bash
python -m src.data_processing
```

This makes/updates:

```text
data/processed/country_energy.csv
```

### 6. Start Jupyter Notebook

```bash
jupyter notebook
```

Execute notebooks from the root of the repository to ensure that the paths of the project are correct.

A suggested order is:

1. `data_exploration.ipynb`
2. `energy_trends.ipynb`
3. `country_comparison.ipynb`
4. `energy_per_capita.ipynb`
5. `energy_and_emissions.ipynb`

### 7. Run the tests

From the repository root:

```bash
python -m pytest -v
```

The tests test data-processing functions and calculations of the helper module.

## Generative AI Use

This project was developed with the support of generative AI tools to review code, offer suggestions for improvement, assist in debugging, and aid in documentation.

The suggestions were given consideration and modified according to the project. Final code, analysis, visualisations and interpretation of the results is my responsibility.

The development prompts are recorded in `GENAI_PROMPTS.md`.

## Author