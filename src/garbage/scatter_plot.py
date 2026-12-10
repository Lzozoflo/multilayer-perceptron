import argparse

from src.graph.visualization import scatter_plot
from src.utils.get_data_frame import get_data


def parser_init() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        description="Data Science & Logistic Regression"
    )

    parser.add_argument(
        "file", nargs="?",
        default=None, help="file CSV en entrée"
    )

    return parser.parse_args()


def main():

    args = parser_init()

    dataset = "datasets/dataset_train.csv"
    if args.file:
        dataset = args.file

    data = get_data(dataset)

    scatter_plot(data)


if __name__ == "__main__":
    main()
