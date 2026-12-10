import argparse
from src.graph.histogram import histogram, all_histogram
from src.utils.get_data_frame import get_data


def parser_init() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        description="Data Science & Logistic Regression"
    )

    parser.add_argument(  # can be called by --all
        "--all_histogram", action="store_true",
        help="Displays all the histogram"
    )

    parser.add_argument(
        "file", nargs="?",
        default=None, help="file CSV en entrée"
    )

    return parser.parse_args()

def main():

    args = parser_init()

    dataset = "datasets/data.csv"
    if args.file:
        dataset = args.file
    # malignant, benign
    data = get_data(dataset, name={1:"malignant_benign"})

    if args.all_histogram:
        all_histogram(data)
    else:
        histogram(data)



if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
