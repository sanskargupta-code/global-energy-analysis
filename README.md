# Global Energy Trends Analysis

## About the project

The project focuses on the changes in the use of energy around the world. I used data from Our World in Data (OWID), and worked with two Jupyter notebooks: one to familiarize myself with the data and to understand its quality, and one to examine global energy trends in more detail in the period from 2000 to 2024.

The primary energy use and share of fossil fuel, renewables and nuclear energy is the main focus. This is not to forecast future energy consumption, but to gain an understanding of what has changed over time.

## Dataset

Additional information about energy can be found in the Energy section of Our World in Data.  
  https://ourworldindata.org/energy
This file should be available locally, as specified by the notebooks.
- Number of rows and columns when notebooks were run: 19,494 rows by 130 columns.
- **Main analysis period:** 2000–2024.
The global-trends analysis's main unit is terawatt-hours (TWh).

The data includes country and regional data series and global and other aggregated series. It covers indicators like total energy, per-capita, electricity generation, energy shares, energy by source and annual changes.

## Project files

### `data_exploration.ipynb`

This notebook is the first look at the dataset. It:

- checks size and column groups of OWID CSV;
- determines the number of entities with standard ISO country codes and looks for rows that lack such a code;
- verifies that there are no duplicate rows or country-year records.
- compares data coverage to previous years, including the lower coverage for 2025;
- checks missing values and zero values in selected energy measures;
- creates a heatmap to show how missing data varies by year;
- Provides summary statistics and distributions of select measures.

This exploration contributed to the decision of how to analyze the data for the main analysis. In other words, country comparisons use the rows with their ISO codes and global trends use the dataset's World row. Raw csv is not modified, it is modified in a working copy for analysis.
The notebook saves its heatmap and distribution plots under
`plots/01_data_exploration`.

### `energy_trends.ipynb`

This notebook shall be on Primary Energy trends in the World 2000-2024. It:

- chooses to use the `World` aggregate rather than aggregate by country and region;
- contrasts total primary energy consumption at the start and at the end of the time period;
- contrasts the qualities of fossil fuels and renewable and nuclear energy;
- determines the proportion of the total primary energy accounted for by each energy source;
- analyzes how much the growth was from year to year, compound annual growth rate (CAGR) and the contribution of fossil fuel growth to the overall growth;
- communicates results and discusses key limitations.
- saves its figures under `plots/02_energy_trends`.

### `country_comparison.ipynb`

This notebook creates `data/processed/country_energy.csv` from the raw OWID
CSV. It keeps country rows for the selected years and renames
`renewables_electricity_share_pct` to `renewables_share_elec`. It then compares
renewable electricity shares across countries and between the first and last
years in the analysis period. It saves charts under `plots/03_country_comparison`.

### `energy_per_capita.ipynb`

This notebook analyzes `total_energy_per_capita_kwh` from the raw OWID CSV.
It filters country and territory rows and the selected years, treats
zero-total-energy rows as missing, and saves reproducible PNG charts under
`plots/04_energy_per_capita`.

Generated notebook PNGs are ignored by Git and can be recreated by running each
notebook.

## Main findings

The outcomes in the Notebook demonstrate that:

- Global primary energy use increased from **105,981.39 TWh in 2000** to **164,494.10 TWh in 2024**, a rise of **55.21%**.
During the same time period, there was a 50.93% growth in fossil-fuel energy consumption.
Renewable energy consumption rose by **260.33%**. This is quite a large increase from a small base.
The use of nuclear energy rose by **9.09%**.
The compound annual growth rate (CAGR) of total primary energy use was **1.85%**.
The absolute growth in total primary energy use was due to fossil fuels alone, at 82.20%.

The selected series and period are representative of the world. They should not be interpreted as providing information on the reasons for changes in energy use.

The data handling and limitations were reviewed.Data handling and limitations were reviewed.

More than just individual countries is included in the `country` column. It also includes areas, historical geographical entities and series of aggregates. If a standard ISO-coded entity is not used, then the exploration notebook will not mix these records in country-level comparisons. The main notebook includes the row provided by OWID as `World` for global analysis.

The exploration notebook also specifies zero values which seem to be missing data in certain instances. The working analysis copy is not modified, but these are treated as being missing. Remember that a zero does not always mean that the value is missing; it may be a reported value.

The primary-energy measures do not correspond to electricity production or energy consumed by end-users. The representation of sources is also influenced by the accounting method of the data set. Furthermore, the coverage of some primary-energy measures is limited to the national level and comparisons should only be made where the data is available.

The year-on-year drop in 2009 and in 2020 are concurrent with significant world events referred to in the notebook. This is not sufficient evidence to imply that these events were the sole cause of the changes.

## Requirements

The notebooks use the following Python packages:

- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `IPython` (available as part of Jupyter/IPython)

Python comes with the standard library of the language and does not require installation separately, as it is the case for the above-mentioned modules.

## How to run the project

Download or clone project repository.
3. Save the CSV file in the data/raw/owid_energy.csv file.
Note: The helper module src/energy_analysis.py should also be available. This file is used to import functions and year settings into the notebooks.
4. Install the following packages:

   ```bash
   pip install pandas numpy matplotlib seaborn ipython jupyter
   ```

5. Start Jupyter from the project folder:

   ```bash
   jupyter notebook
   ```

Run the notebooks `data_exploration.ipynb` first and then `energy_trends.ipynb.

The notebooks now search for the project folder from where they are started with Jupyter. The easiest way to ensure that the expected paths work is to run Jupyter from the repository root.

## Generative AI use

The notebooks were reviewed with the support of Generative AI to identify potential areas for improvement and create project documentation. Compared the suggestions to project files and take responsibility for the analysis and final work.

The list of prompts that are used with generative AI tools is available in a separate file: GENAI_PROMPTS.md. This should be the actual prompts that were used during the project.

## Author

Please be sure to enter your name and course information before submitting.
