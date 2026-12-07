"""
Exercise 1: Box plots of the ages of survivors and non-survivors.

Modify the program so that it displays box-plots of the ages
for those who survived, and those who died:

1. Create the figure `fig` and axes `ax` using `plt.subplots()`

2. Set the title of the visualisation

3. Set the label for the y-axis

4. Display horizontal grid-lines using `ax.grid(axis="y")`

5. Display multiple box plots using the `ages_by_survival` dictionary

   ```py
   ax.boxplot(ages_by_survival.values(),
              tick_labels=ages_by_survival.keys(),
              showmeans=True,
              meanline=True)
   ```

6. Show the visualisation

7. Save the figure


@author: Mark Crowe

@url: <https://www.github.com/a00349034/titanic-matplotlib-dv-py/>
"""

import os

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from support import (
    TITANIC_DATA_FILE_NAME,
    get_cleaned_file_path,
    get_csv_file_path,
    get_output_file_path,
    make_file_directory,
)


def load_cleaned_passengers(data_file_path: str) -> tuple[str, list[str]]:
    """
    Read the Titanic data file into the columns Exercise 1 needs, Survived
    and Age, keeping only the passengers with a valid age.

    :param data_file_path: The path of the Titanic CSV file.
    :return: The column headers line, and the corrected list: a survived and
             age line for every passenger whose age is a number. Passengers
             with a missing or invalid age are reported and left out.
    """
    cleaned_list = []

    with open(data_file_path, encoding="utf-8") as data_file:
        survived, _, _, _, age, _, _ = data_file.readline().split(",")
        headers = f"{survived},{age}\n"

        for line in data_file:
            survived, _, name, _, age, _, _ = line.split(",")

            try:
                _ = float(age)
                cleaned_list.append(f"{survived},{age}\n")
            except ValueError:
                print("Missing or invalid age for passenger", name)

    return headers, cleaned_list


def save_cleaned_passengers(
    headers: str, cleaned_list: list[str], file_path: str
) -> None:
    """
    Save the corrected list as a CSV file, with the column headers first.

    :param headers: The column headers line.
    :param cleaned_list: The passengers' lines to save.
    :param file_path: Where to save the cleaned file.
    """
    with open(file_path, "w", encoding="utf-8", newline="\n") as file:
        _ = file.write(headers)
        file.writelines(cleaned_list)


def clean_titanic_data(data_file_path: str = TITANIC_DATA_FILE_NAME) -> None:
    """
    Build Exercise 1's corrected list of passengers and save it beside the
    data file as its cleaned file.

    :param data_file_path: The Titanic CSV file to read.
    """
    headers, cleaned_list = load_cleaned_passengers(data_file_path)
    save_cleaned_passengers(
        headers, cleaned_list, get_cleaned_file_path(data_file_path, "ex1")
    )


def load_ages_by_survival(cleaned_file_path: str) -> dict[str, list[float]]:
    """
    Read the cleaned Titanic data file and sort the passengers' ages by
    survival. Every age in it is valid, so each one is read as it is.

    :param cleaned_file_path str: The path of the cleaned Titanic CSV file.
    :return dict[str, list[float]]: A dictionary with the keys "survived" and "died", each holding
             a list of ages.
    """
    ages_by_survival_dict = {"survived": [], "died": []}

    with open(cleaned_file_path, encoding="utf-8") as cleaned_file:
        _ = cleaned_file.readline()  # discard the column headers

        for line in cleaned_file:
            survived, age = line.strip().split(",")

            if survived == "0":
                ages_by_survival_dict["died"].append(float(age))
            else:
                ages_by_survival_dict["survived"].append(float(age))

    return ages_by_survival_dict


def build_box_plots(ages_by_survival_dict: dict[str, list[float]]) -> Figure:
    """
    Build a figure of box plots comparing the ages of survivors and
    non-survivors, with mean lines.

    :param ages_by_survival_dict: Lists of ages keyed by "survived" and "died".
    :return: The figure, not yet shown or saved.
    """
    # 1. Create the figure fig and axes ax using plt.subplots()
    fig, ax = plt.subplots()

    # 2. Set the title of the visualisation
    _ = ax.set_title("Age Comparison of Survivors vs Non-Survivors")

    # 3. Set the label for the y-axis
    _ = ax.set_ylabel("Age (years)")

    # 4. Display horizontal grid-lines
    ax.grid(axis="y")

    # 5. Display multiple box plots using the ages_by_survival_dict dictionary
    _ = ax.boxplot(
        ages_by_survival_dict.values(),
        tick_labels=ages_by_survival_dict.keys(),
        showmeans=True,
        meanline=True,
    )
    return fig


def exercise_one(
    data_file_path: str = TITANIC_DATA_FILE_NAME,
    output_file_path: str = "titanic1.png",
) -> None:
    """
    Load the cleaned data, making the cleaned file first if it isn't there,
    then save the box plots as a PNG and show them.

    :param data_file_path: The Titanic CSV file to read.
    :param output_file_path: Where to save the PNG. Its folder is made if
                             it isn't there.
    """
    cleaned_file_path = get_cleaned_file_path(data_file_path, "ex1")

    if not os.path.exists(cleaned_file_path):
        clean_titanic_data(data_file_path)

    ages_by_survival_dict = load_ages_by_survival(cleaned_file_path)
    fig = build_box_plots(ages_by_survival_dict)

    # 7. Save the figure, before showing it: a figure too big for the
    #    screen is shrunk to fit its window, and would be saved that way
    make_file_directory(output_file_path)
    fig.savefig(output_file_path)

    # 6. Show the visualisation
    plt.show()


def main() -> None:
    """
    Run Exercise 1 on the data file in the project's assets folder,
    saving the PNG to its figures folder.
    """
    exercise_one(
        get_csv_file_path(TITANIC_DATA_FILE_NAME),
        get_output_file_path("titanic1.png"),
    )


if __name__ == "__main__":
    main()
