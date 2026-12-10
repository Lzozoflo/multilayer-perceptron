import sys


__all__ = ["printerr"]


def printerr(msg: str) -> None:
    print(f"Error: {msg}", file=sys.stderr)


def main():
    """Main function for testing."""
    test = "oupsi"
    printerr(f"test: {test}")


if __name__ == "__main__":
    main()
