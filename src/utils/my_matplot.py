import matplotlib.pyplot as plt


__all__ = ["esc_key_plt", "full_screen_plt"]


def esc_key_plt():
    def on_key(event):
        if event.key == 'escape':
            plt.close(event.canvas.figure)
    plt.gcf().canvas.mpl_connect('key_press_event', on_key)


def full_screen_plt():
    mng = plt.get_current_fig_manager()
    backend = plt.get_backend().lower()
    if "qt" in backend:
        mng.window.showMaximized()
    elif "tk" in backend:
        try:
            mng.window.state("zoomed")  # Windows / macOS
        except Exception:
            mng.window.attributes("-zoomed", True)  # Linux (X11)
    elif "wx" in backend:
        mng.window.Maximize(True)


def main():
    """Main function for testing."""

    import argparse

    def parser_init() -> argparse.Namespace:

        parser = argparse.ArgumentParser(
            description="Tester of utils function matplot"
        )

        parser.add_argument(
            "--all", action="store_true",
            help="Use all option."
        )

        parser.add_argument(
            "--close", action="store_true",
            help="Use all option."
        )

        parser.add_argument(
            "--fullscreen", action="store_true",
            help="Use all option."
        )
        return parser.parse_args()

    args = parser_init()

    if args.close or args.all:
        esc_key_plt()
    if args.fullscreen or args.all:
        full_screen_plt()

    plt.title("Test close with escape")
    plt.plot([3, 8, 1, 10], linestyle='dotted')
    plt.show()


if __name__ == "__main__":
    main()
