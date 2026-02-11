from load_csv import load
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


def plot_life_vs_gdp(year: int = 1900):
    """
    Plots life expectancy vs GDP per capital
    for all countries in the given year.
    """
    life_df = load("../life_expectancy_years.csv")
    gdp_df = load("../income_per_person_gdpper_ppp_inflation_adjusted.csv")

    if life_df is None or gdp_df is None:
        print("Error loading datasets")
        return

    year_col = str(year)
    if year_col not in life_df.columns or year_col not in gdp_df.columns:
        print(f"Year {year} not found in one of the datasets")
        return

    life_values = life_df[year_col]
    gdp_values = gdp_df[year_col]

    plt.figure(figsize=(8, 6))
    plt.scatter(gdp_values, life_values, color='blue')

    plt.xlabel("Gross domestic product")
    plt.xscale("log")
    plt.gca().xaxis.set_major_formatter(FuncFormatter(gdp_formatter))

    plt.ylabel(f"Life expectancy in {year}")

    plt.title(f"{year}")
    plt.show()


def gdp_formatter(x, pos):
    """
    Formats gbd like "1K" or "10K"
    """
    if x >= 1000:
        return f"{int(x/1000)}K"
    else:
        return str(int(x))


if __name__ == "__main__":
    plot_life_vs_gdp(1900)
