"""
Run every exercise for the submission: the four Titanic exercises of
Part 1, then the network intrusions visualisations of Part 2.

Each one saves its PNG, then opens its figure in a window. Close the window
to move on to the next.


@author: Mark Crowe

@url: <https://www.github.com/a00349034/titanic-matplotlib-dv-py/>
"""

import mpl_net_viz
import mpl_titanic1
import mpl_titanic2
import mpl_titanic3
import mpl_titanic4
from support import TITANIC_DATA_FILE_NAME, get_csv_file_path, get_output_file_path


def main() -> None:
    """
    Run Part 1's Exercises 1 to 4 and Part 2, reading the data files from
    the project's assets folder and saving every PNG to its figures folder.
    """
    titanic_data_file_path = get_csv_file_path(TITANIC_DATA_FILE_NAME)
    network_data_file_path = get_csv_file_path("net-data.csv")

    mpl_titanic1.exercise_one(
        titanic_data_file_path, get_output_file_path("titanic1.png")
    )
    mpl_titanic2.exercise_two(
        titanic_data_file_path, get_output_file_path("titanic2.png")
    )
    mpl_titanic3.exercise_three(
        titanic_data_file_path, get_output_file_path("titanic3.png")
    )
    mpl_titanic4.exercise_four(
        titanic_data_file_path, get_output_file_path("titanic4.png")
    )
    mpl_net_viz.part_two(
        network_data_file_path, get_output_file_path("net_viz.png")
    )


if __name__ == "__main__":
    main()
