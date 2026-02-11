import matplotlib.pyplot as plt
from load_csv import load


def plot_country_life_expectancy(path: str, country_name: str):
    """
    Loads a dataset from 'path' and plots the life expectancy
    for the given country.
    """
    df = load(path)
    if df is None:
        return

    if country_name not in df['country'].values:
        print(f"Error: Country '{country_name}' not found in dataset")
        return

    country_data = df[df['country'] == country_name]

    years = list(map(int, df.columns[1:]))
    life_exp = country_data.iloc[0, 1:].tolist()

    plt.figure(figsize=(7, 5))
    plt.plot(years, life_exp, color='blue')
    plt.title(f"Life Expectancy Over Years: {country_name}")
    plt.xlabel("Year")
    plt.ylabel("Life Expectancy")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    plot_country_life_expectancy("../life_expectancy_years.csv", "France")
