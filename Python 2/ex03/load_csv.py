import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """
    Loads a CSV dataset from the given path.
    Prints its dimensions (rows, columns).
    Returns a pandas DataFrame or None if the file cannot be loaded.
    """
    try:
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: File '{path}' is empty or has bad format.")
        return None
    except pd.errors.ParserError:
        print(f"Error: File '{path}' could not be parsed.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
