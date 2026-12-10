import pandas as pd
from pathlib import Path
from src.utils.printerr import printerr


__all__ = ["get_data"]


def get_data(path: str, header=None, name={}) -> pd.DataFrame:
    """Charge un fichier CSV et vérifie la conformité de ses colonnes."""
    csv_path = Path(__file__).parents[2] / path

    try:

        data = pd.read_csv(csv_path, header=header)

    except PermissionError as e:
        raise PermissionError(f"Permission refusée : {csv_path}") from e
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Fichier introuvable : {csv_path}") from e
    except (pd.errors.EmptyDataError, pd.errors.ParserError) as e:
        raise ValueError(f"Fichier CSV vide ou corrompu : {csv_path}") from e

    if header is not None and list(data.columns) != header:
        raise ValueError(
            f"HEADER invalide. Attendu : {header}, reçu : {list(data.columns)}"
        )
    if header == None:
        data.columns = [name.get(i, f"col_{i+1}") for i in range(data.shape[1])]

    return data


def main():
    """Main function for testing."""

    test_files = [
        "datasets/dataset_train.csv",
        "datasets/dataset_notfound.csv",
        "datasets/dataset_chmod.csv",
        "datasets/dataset_header.csv",
    ]

    for file_path in test_files:
        try:
            df = get_data(file_path)
            print(f"[OK] {file_path} chargé ({len(df)} lignes)")
        except (FileNotFoundError, PermissionError, ValueError) as err:
            printerr(str(err))


if __name__ == "__main__":
    main()
