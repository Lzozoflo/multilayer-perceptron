import matplotlib.pyplot as plt 
import pandas as pd
from src.utils.printerr import printerr
from src.utils.my_matplot import esc_key_plt, full_screen_plt


def all_histogram(data: pd.DataFrame):
    try:

        fig, grid = plt.subplots(nrows=8, ncols=4, figsize=(16, 20))
        fig.suptitle("DSLR - Histogram / Subject", fontsize=16)

        # get array from grid
        array_graph = grid.flatten()


        malignant = data[data["malignant_benign"] == "M"]
        benign = data[data["malignant_benign"] == "B"]


        header = data.columns[2:]

        for i, col in enumerate(header):
            graph = array_graph[i]

            graph.hist(malignant[col], alpha=0.5, label="Malignant (M)")
            graph.hist(benign[col], alpha=0.5, label="Benign (B)")
            
            graph.set_title(col, fontsize=10)
            graph.grid(True, alpha=0.3)

        for j in range(len(header), len(array_graph)):
            fig.delaxes(array_graph[j])

        handles, labels = array_graph[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="lower right", fontsize=12)
        
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        full_screen_plt()
        esc_key_plt()
        plt.show()


    except (ValueError, KeyError) as e:
        printerr(f"{e}")


def histogram(data: pd.DataFrame):
    try:

        malignant = data[data["malignant_benign"] == "M"]
        benign = data[data["malignant_benign"] == "B"]


        header = data.columns[2:]
        # print(header)
        for col in header:
            plt.figure()

            plt.hist(malignant[col], alpha=0.5, label="Malignant (M)")
            plt.hist(benign[col], alpha=0.5, label="Benign (B)")
            
            plt.title(f"Distribution de {col}")
            plt.legend()
            full_screen_plt()
            esc_key_plt()
            plt.show()








    except (ValueError, KeyError) as e:
        printerr(f"{e}")

# col_2  == B | M sort it then 