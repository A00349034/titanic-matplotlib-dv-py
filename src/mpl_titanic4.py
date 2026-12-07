"""
Exercise 4: Stacked bar charts.

Modify the program so that it displays the following stacked bar
charts in a single figure:

1. Create the figure `fig` and axes `axs` using `plt.subplots(????)`

   The variable `axs` should allow 1 visualisations to be displayed
   in a 1 x 2 grid (1 row, 2 columns) with a figure size of 10" by 5".

2. For both of the visualisations, set the title, x-axis label and
   y-axis label

3. For the first stacked bar chart:

   - (a) Display a bar chart of the number of passengers in each
     passenger class who survived, with a label and assign to a
     variable:

     ```py
     pclass_survived = axs[0].bar(survival_by_pclass.keys(),
                                  survived_by_class_list,
                                  label="Survived")
     ```

   - (b) Display a bar chart of the number of passengers in each
     passenger class who died, with a label and with the bottom of
     the bars set to the top of the bars from part (a), and assign to
     a variable:

     ```py
     pclass_died = axs[0].bar(survival_by_pclass.keys(),
                              died_by_class_list,
                              label="Died",
                              bottom=survived_by_class_list)
     ```

   - (c) Display a legend using the bar charts from (a) and (b):

     ```py
     axs[0].legend(handles=[pclass_survived, pclass_died])
     ```

4. Repeat Step 3 for the passengers by gender, using the
   corresponding data structures.

5. Show the visualisations

6. Save the figure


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
) -> tuple[dict[str, list[int]], dict[str, list[int]]]:
    """
    Read the Titanic data file and count who died and who survived, by
    passenger class and by gender.

    :param data_file_path: The path of the Titanic CSV file.
    :return: Two dictionaries, by passenger class and by gender, each value
             a list of [number who died, number who survived].
    """
    # index 0 is the number who died, index 1 the number who survived
    survival_by_passenger_class_dict = {"1": [0, 0], "2": [0, 0], "3": [0, 0]}
    survival_by_gender_dict = {"female": [0, 0], "male": [0, 0]}

    with open(data_file_path, encoding="utf-8") as data_file:
        _ = data_file.readline()  # discard the column headers

        for line in data_file:
            survived, passenger_class, _, gender, _, _, _ = line.strip().split(",")
            survived = int(survived)
            survival_by_passenger_class_dict[passenger_class][survived] += 1
            survival_by_gender_dict[gender][survived] += 1

    return survival_by_passenger_class_dict, survival_by_gender_dict


def build_stacked_bar_charts(
    survival_by_passenger_class_dict: dict[str, list[int]],
    survival_by_gender_dict: dict[str, list[int]],
) -> Figure:
    """
    Build a figure of two stacked bar charts side by side: survivors with
    those who died stacked on top, by passenger class and by gender.

    :param survival_by_passenger_class_dict: [died, survived] for each class.
    :param survival_by_gender_dict: [died, survived] for each gender.
    :return: The figure, not yet shown or saved.
    """
    died_by_class_list = [
        value[0] for value in survival_by_passenger_class_dict.values()
    ]
    survived_by_class_list = [
        value[1] for value in survival_by_passenger_class_dict.values()
    ]
    died_by_gender_list = [value[0] for value in survival_by_gender_dict.values()]
    survived_by_gender_list = [value[1] for value in survival_by_gender_dict.values()]

    # 1. Create the figure fig and axes axs: 1 row, 2 columns, 10" by 5"
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))
    _ = fig.suptitle("Titanic Survival")

    # 2. For both of the visualisations, set the title, x-axis and y-axis labels
    _ = axs[0].set_title("Survival by Class")
    _ = axs[0].set_xlabel("Passenger class")
    _ = axs[0].set_ylabel("Number of passengers")
    _ = axs[1].set_title("Survival by Gender")
    _ = axs[1].set_xlabel("Gender")
    _ = axs[1].set_ylabel("Number of passengers")

    # 3. (a) The passengers in each class who survived
    passenger_class_survived = axs[0].bar(
        survival_by_passenger_class_dict.keys(),
        survived_by_class_list,
        label="Survived",
    )
    # 3. (b) Those who died, stacked on top of those who survived
    passenger_class_died = axs[0].bar(
        survival_by_passenger_class_dict.keys(),
        died_by_class_list,
        bottom=survived_by_class_list,
        label="Died",
    )
    # 3. (c) A legend using the bar charts from (a) and (b)
    _ = axs[0].legend(handles=[passenger_class_survived, passenger_class_died])

    # 4. Repeat Step 3 for the passengers by gender
    gender_survived = axs[1].bar(
        survival_by_gender_dict.keys(), survived_by_gender_list, label="Survived"
    )
    gender_died = axs[1].bar(
        survival_by_gender_dict.keys(),
        died_by_gender_list,
        bottom=survived_by_gender_list,
        label="Died",
    )
    _ = axs[1].legend(handles=[gender_survived, gender_died])
    return fig


def exercise_four(
    data_file_path: str = TITANIC_DATA_FILE_NAME,
    output_file_path: str = "titanic4.png",
) -> None:
    """
    Load the data, then save the stacked bar charts as a PNG and show them.

    :param data_file_path: The Titanic CSV file to read.
    :param output_file_path: Where to save the PNG. Its folder is made if
                             it isn't there.
    """
    fig = build_stacked_bar_charts(*load_survival_counts(data_file_path))

    # 6. Save the figure, before showing it: a figure too big for the
    #    screen is shrunk to fit its window, and would be saved that way
    make_file_directory(output_file_path)
    fig.savefig(output_file_path)

    # 5. Show the visualisations
    plt.show()


def main() -> None:
    """
    Run Exercise 4 on the data file in the project's assets folder,
    saving the PNG to its figures folder.
    """
    exercise_four(
        get_csv_file_path(TITANIC_DATA_FILE_NAME),
        get_output_file_path("titanic4.png"),
    )


if __name__ == "__main__":
    main()
