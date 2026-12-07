"""
Exercise 2: Pie charts of survival.

Modify the program so that it displays pie charts representing
the proportions of each of the categories for the survivors:

1. Create a Figure `fig` and Axes `axs` which can show the three
   plots in a single row:

   ```py
   fig, axs = plt.subplots(1, 3, figsize=(15, 10))
   ```

   `(1, 3)` means 1 row and 3 columns. If you want 3 rows and
   1 column, use `subplots(3)`

   `figsize=(15, 10)` specifies that the figure should be 15 inches
   wide and 10 inches high

   You can set a title for the figure using `fig.suptitle(text)`

   You'll refer to the 3 plots as `axs[0]`, `axs[1]` and `axs[2]`

2. For each of the 3 pie charts:

   - (a) Set the title of the visualisation

   - (b) Display the pie chart using the corresponding dictionary,
         for example

     ```py
     ax[0].pie(survival_by_gender.values(),
               labels=survival_by_gender.keys(),
               autopct="%.0f%%")
     ```

3. Show the visualisations

4. Save the figure


@author: Mark Crowe

@url: <https://www.github.com/a00349034/titanic-matplotlib-dv-py/>
"""

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from support import (
    TITANIC_DATA_FILE_NAME,
    get_csv_file_path,
    get_output_file_path,
    make_file_directory,
)


def load_survival_counts(
    data_file_path: str,
) -> tuple[dict[str, int], dict[str, int], dict[str, int]]:
    """
    Read the Titanic data file and count the survivors by category.

    :param data_file_path: The path of the Titanic CSV file.
    :return: The number of survivors by gender, by passenger class and by
             port of embarkation. A survivor with no port is left out of
             the port counts.
    """
    survival_by_gender_dict = {}
    survival_by_passenger_class_dict = {}
    survival_by_port_dict = {}

    with open(data_file_path, encoding="utf-8") as data_file:
        _ = data_file.readline()  # discard the column headers

        for line in data_file:
            survived, passenger_class, _, gender, _, _, embarked = (
                line.strip().split(",")
            )

            if survived == "1":
                survival_by_gender_dict[gender] = (
                    survival_by_gender_dict.get(gender, 0) + 1
                )
                survival_by_passenger_class_dict[passenger_class] = (
                    survival_by_passenger_class_dict.get(passenger_class, 0) + 1
                )
                if embarked:
                    survival_by_port_dict[embarked] = (
                        survival_by_port_dict.get(embarked, 0) + 1
                    )

    return (
        survival_by_gender_dict,
        survival_by_passenger_class_dict,
        survival_by_port_dict,
    )


def build_pie_charts(
    survival_by_gender_dict: dict[str, int],
    survival_by_passenger_class_dict: dict[str, int],
    survival_by_port_dict: dict[str, int],
) -> Figure:
    """
    Build a figure of three pie charts in a row, showing the proportions of
    survivors by gender, by passenger class and by port of embarkation.

    :param survival_by_gender_dict: The number of survivors of each gender.
    :param survival_by_passenger_class_dict: The number of survivors in each class.
    :param survival_by_port_dict: The number of survivors from each port.
    :return: The figure, not yet shown or saved.
    """
    # 1. Create a Figure fig and Axes axs which can show the three plots in a row
    fig, axs = plt.subplots(1, 3, figsize=(15, 10))
    _ = fig.suptitle("Titanic Survivors")

    # 2. For each of the 3 pie charts: (a) set the title, (b) display the pie chart
    _ = axs[0].set_title("Survivors by Gender")
    _ = axs[0].pie(
        survival_by_gender_dict.values(),
        labels=survival_by_gender_dict.keys(),
        autopct="%.0f%%",
    )

    _ = axs[1].set_title("Survivors by Passenger Class")
    _ = axs[1].pie(
        survival_by_passenger_class_dict.values(),
        labels=survival_by_passenger_class_dict.keys(),
        autopct="%.0f%%",
    )

    _ = axs[2].set_title("Survivors by Port of Embarkation")
    _ = axs[2].pie(
        survival_by_port_dict.values(),
        labels=survival_by_port_dict.keys(),
        autopct="%.0f%%",
    )
    return fig


def exercise_two(
    data_file_path: str = TITANIC_DATA_FILE_NAME,
    output_file_path: str = "titanic2.png",
) -> None:
    """
    Load the data, then save the pie charts as a PNG and show them.

    :param data_file_path: The Titanic CSV file to read.
    :param output_file_path: Where to save the PNG. Its folder is made if
                             it isn't there.
    """
    fig = build_pie_charts(*load_survival_counts(data_file_path))

    # 4. Save the figure, before showing it: a figure too big for the
    #    screen is shrunk to fit its window, and would be saved that way
    make_file_directory(output_file_path)
    fig.savefig(output_file_path)

    # 3. Show the visualisations
    plt.show()


def main() -> None:
    """
    Run Exercise 2 on the data file in the project's assets folder,
    saving the PNG to its figures folder.
    """
    exercise_two(
        get_csv_file_path(TITANIC_DATA_FILE_NAME),
        get_output_file_path("titanic2.png"),
    )


if __name__ == "__main__":
    main()
