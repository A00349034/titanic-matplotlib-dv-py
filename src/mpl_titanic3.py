"""
Exercise 3: Additional visualisations.

Modify the program so that it displays the following
visualisations in a single figure:

1. Create the figure `fig` and axes `axs` using `plt.subplots(2, 2)`

   The variable `axs` should allow 4 visualisations to be displayed
   in a 2 x 2 grid.

2. For each of the visualisations:

   - (a) Set the title, x-axis label and y-axis label of the
     visualisation

   - (b) Add grid lines as appropriate, e.g. `ax[0, 1].grid(axis="y")`
     `ax[1, 1].grid(axis="both")`

   - (c) Display the visualisation using its row and column number,
     e.g. `axs[0, 0]`

   Pie chart:

   ```py
   axs[0, 0].pie(survival_dict.values(),
                 labels=survival_dict.keys(),
                 autopct="%.0f%%")
   ```

   Bar chart:

   ```py
   axs[0, 1].bar(pclass_dict.keys(), pclass_dict.values())
   ```

   Histogram:

   ```py
   bins = range(0, int(max(ages_list)) + 10, 10)
   axs[1, 0].hist(ages_list, bins, edgecolor="black")
   ```

   Scatter plot:

   ```py
   axs[1, 1].scatter(x=ages_list, y=fares_list, marker=".", s=2)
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


def load_passenger_data(
    data_file_path: str,
) -> tuple[dict[str, int], list[float], list[float], dict[str, int]]:
    """
    Read the Titanic data file into the data structures for the four plots.

    :param data_file_path: The path of the Titanic CSV file.
    :return: The survival counts, the passengers' ages, their fares (only for
             passengers with an age, so each fare pairs with an age) and
             the number of passengers in each class.
    """
    survival_dict = {"survived": 0, "died": 0}
    ages_list = []
    fares_list = []
    passenger_class_dict = {"1": 0, "2": 0, "3": 0}

    with open(data_file_path, encoding="utf-8") as data_file:
        _ = data_file.readline()  # discard the column headers

        for line in data_file:
            survived, passenger_class, name, _, age, fare, _ = line.split(",")

            if age:
                ages_list.append(float(age))
                fares_list.append(float(fare))
            else:
                print("Missing age for passenger", name)

            if survived == "0":
                survival_dict["died"] += 1
            else:
                survival_dict["survived"] += 1

            passenger_class_dict[passenger_class] = (
                passenger_class_dict.get(passenger_class, 0) + 1
            )

    return survival_dict, ages_list, fares_list, passenger_class_dict


def build_visualisations(
    survival_dict: dict[str, int],
    ages_list: list[float],
    fares_list: list[float],
    passenger_class_dict: dict[str, int],
) -> Figure:
    """
    Build a 2 x 2 figure: a pie chart of survival, a bar chart of passengers
    by class, a histogram of ages and a scatter plot of fare against age.

    :param survival_dict: The number who survived and who died.
    :param ages_list: The passengers' ages.
    :param fares_list: The fares, one for each age in ages_list.
    :param passenger_class_dict: The number of passengers in each class.
    :return: The figure, not yet shown or saved.
    """
    # 1. Create the figure fig and axes axs using plt.subplots(2, 2)
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    _ = fig.suptitle("The Titanic Data Set")

    # 2. For each visualisation: (a) title and axis labels, (b) grid lines,
    #    (c) display it by its row and column number

    # Pie chart
    _ = axs[0, 0].set_title("Survival")
    _ = axs[0, 0].pie(
        survival_dict.values(), labels=survival_dict.keys(), autopct="%.0f%%"
    )

    # Bar chart
    _ = axs[0, 1].set_title("Passengers by Class")
    _ = axs[0, 1].set_xlabel("Passenger class")
    _ = axs[0, 1].set_ylabel("Number of passengers")
    axs[0, 1].grid(axis="y")
    _ = axs[0, 1].bar(passenger_class_dict.keys(), passenger_class_dict.values())

    # Histogram
    _ = axs[1, 0].set_title("Ages of Passengers")
    _ = axs[1, 0].set_xlabel("Age in years")
    _ = axs[1, 0].set_ylabel("Number of passengers")
    axs[1, 0].grid(axis="y")
    bins = range(0, int(max(ages_list)) + 10, 10)
    _ = axs[1, 0].set_xticks(bins)
    _ = axs[1, 0].hist(ages_list, bins, edgecolor="black")

    # Scatter plot
    _ = axs[1, 1].set_title("Fare against Age")
    _ = axs[1, 1].set_xlabel("Age in years")
    _ = axs[1, 1].set_ylabel("Fare")
    axs[1, 1].grid(axis="both")
    _ = axs[1, 1].scatter(x=ages_list, y=fares_list, marker=".", s=2)
    return fig


def exercise_three(
    data_file_path: str = TITANIC_DATA_FILE_NAME,
    output_file_path: str = "titanic3.png",
) -> None:
    """
    Load the data, then save the four visualisations as a PNG and show them.

    :param data_file_path: The Titanic CSV file to read.
    :param output_file_path: Where to save the PNG. Its folder is made if
                             it isn't there.
    """
    fig = build_visualisations(*load_passenger_data(data_file_path))

    # 4. Save the figure, before showing it: a figure too big for the
    #    screen is shrunk to fit its window, and would be saved that way
    make_file_directory(output_file_path)
    fig.savefig(output_file_path)

    # 3. Show the visualisations
    plt.show()


def main() -> None:
    """
    Run Exercise 3 on the data file in the project's assets folder,
    saving the PNG to its figures folder.
    """
    exercise_three(
        get_csv_file_path(TITANIC_DATA_FILE_NAME),
        get_output_file_path("titanic3.png"),
    )


if __name__ == "__main__":
    main()
