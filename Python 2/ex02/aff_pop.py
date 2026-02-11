import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from load_csv import load


def compare_countries_pop(path: str, country1: str, country2: str):
    """
    Loads a dataset from 'path' and plots population
    for two countries from 1800 to 2050.
    Each country is a separate line with legend.
    """
    df = load(path)
    if df is None:
        return

    for country in [country1, country2]:
        if country not in df['country'].values:
            print(f"Error: Country '{country}' not found in dataset")
            return

    years = [col for col in df.columns[1:] if 1800 <= int(col) <= 2050]

    pop1 = df[df['country'] == country1].iloc[0][years].apply(str_to_number)
    pop2 = df[df['country'] == country2].iloc[0][years].apply(str_to_number)

    plt.figure(figsize=(7, 5))
    plt.plot(years, pop1, color='green', label=country1, linewidth=2)
    plt.plot(years, pop2, color='blue', label=country2, linewidth=2)

    plt.title(f"Population Comparison: {country1} vs {country2}")

    plt.xlabel("Year")
    plt.xticks(years[::40])

    plt.ylabel("Population")
    plt.gca().yaxis.set_major_formatter(mtick.FuncFormatter
                                        (lambda x, _: f'{int(x/1_000_000)}M'))

    plt.legend()
    plt.grid(True)
    plt.show()


def str_to_number(s: str) -> float:
    """
    Convert strings like '29M' or '1.2B' to float numbers.
    """
    if isinstance(s, (int, float)):
        return float(s)
    s = s.strip()
    if s.endswith("M"):
        return float(s[:-1]) * 1_000_000
    elif s.endswith("B"):
        return float(s[:-1]) * 1_000_000_000
    else:
        return float(s)


if __name__ == "__main__":
    compare_countries_pop("../population_total.csv", "France", "Belgium")
