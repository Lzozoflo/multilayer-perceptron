import pandas as pd
import matplotlib.pyplot as plt
from src.utils.define import HEADER, HOGWARTS_HOUSE
from src.utils.printerr import printerr
from src.utils.my_matplot import esc_key_plt, full_screen_plt


SIZE_DOT = 1
ALPHA_COLOR = 0.5


def plt_utils():
    full_screen_plt()
    esc_key_plt()
    plt.show()


def all_histogram(data: pd.DataFrame):
    try:
        subjects = HEADER[6:]

        # grid 4x4
        fig, grid = plt.subplots(nrows=4, ncols=4)
        fig.suptitle("DSLR - Histogram / Subject", fontsize=16)

        # get array from grid
        array_graph = grid.flatten()

        for i, subject in enumerate(subjects):
            graph = array_graph[i]

            for house, color in HOGWARTS_HOUSE.items():
                idx_house = data['Hogwarts House'] == house
                scores = data[idx_house][subject].dropna()
                graph.hist(
                    scores, bins=25, alpha=0.5, label=house, color=color
                )

            graph.set_title(subject, fontsize=10)
            graph.grid(True, alpha=0.3)

            # une legende / graph
            # graph.legend()

        for j in range(len(subjects), len(array_graph)):
            fig.delaxes(array_graph[j])

        # une seule legende pour tout le graph
        handles, labels = array_graph[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="lower right", fontsize=12)

        plt_utils()

    except (ValueError, KeyError) as e:
        printerr(f"{e}")


def histogram(data: pd.DataFrame):
    try:
        subject = 'Care of Magical Creatures'

        plt.figure()
        for house, color in HOGWARTS_HOUSE.items():
            idx_house = data['Hogwarts House'] == house
            scores = data[idx_house][subject]
            plt.hist(
                scores, bins=25, label=house, color=color, alpha=0.5
            )

            plt.title(
                f"DSLR - Most Homogeneous Histogram\n{subject}", fontsize=13
            )
            plt.grid(True, alpha=0.3)

            # une legende / graph
            plt.legend()

        plt_utils()

    except (ValueError, KeyError) as e:
        printerr(f"{e}")


def scatter_plot(data: pd.DataFrame):
    try:
        subjects = HEADER[6:]

        len_subjects = len(subjects)
        for col in range(0, len_subjects):
            for row in range(0, len_subjects):

                if col == row:
                    break

                plt.figure()
                plt.xlabel(subjects[col])
                plt.ylabel(subjects[row])
                for house, color in HOGWARTS_HOUSE.items():
                    idx_house = data['Hogwarts House'] == house
                    scores0 = data[idx_house][subjects[col]]
                    scores1 = data[idx_house][subjects[row]]

                    plt.scatter(
                        scores0, scores1,
                        label=house, color=color, alpha=0.8
                    )
                plt.grid(True, alpha=0.3)
                plt.legend()
                plt_utils()

    except (ValueError, KeyError) as e:
        printerr(f"{e}")


def pair_plot(data: pd.DataFrame):

    try:
        subjects = HEADER[6:]

        len_subjects = len(subjects)
        fig, grid = plt.subplots(nrows=len_subjects, ncols=len_subjects)
        fig.suptitle("DSLR - Scatter Plot / Subject", fontsize=16)

        for col in range(len_subjects):
            for row in range(len_subjects):
                ax = grid[row, col]
                if col <= row:
                    for house, color in HOGWARTS_HOUSE.items():
                        idx_house = data["Hogwarts House"] == house
                        scores0 = data[idx_house][subjects[col]]
                        if col == row:
                            ax.hist(
                                scores0, bins=25,
                                alpha=ALPHA_COLOR,
                                label=house,
                                color=color
                            )
                        else:
                            scores1 = data[idx_house][subjects[row]]
                            ax.scatter(
                                scores0,
                                scores1,
                                color=color,
                                alpha=ALPHA_COLOR,
                                s=SIZE_DOT,
                                label=house if (row == 1 and col == 0) else "",
                            )

                    ax.grid(True, alpha=0.3)
                    ax.tick_params(axis="both", which="major", labelsize=6)

                    if row == len_subjects - 1:
                        ax.set_xlabel(subjects[col], fontsize=6, rotation=20)
                    else:
                        ax.set_xticklabels([])

                    if col == 0:
                        ax.set_ylabel(
                            subjects[row],
                            fontsize=6, rotation=60, labelpad=20
                        )
                    else:
                        ax.set_yticklabels([])
                else:
                    ax.set_visible(False)

        handles, labels = grid[1, 0].get_legend_handles_labels()
        fig.legend(
            handles, labels, loc="upper right", fontsize=16, markerscale=10
        )

        plt.subplots_adjust(
            wspace=0.15, hspace=0.15,
            top=0.98, left=0.05, bottom=0.06, right=0.98
        )

        plt_utils()

    except (ValueError, KeyError) as e:
        printerr(f"{e}")
