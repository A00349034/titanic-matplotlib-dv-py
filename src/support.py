"""
Support: the code the exercise programs share.

The project's files: the name of the Titanic data file, the names of each
exercise's cleaned copy of it, and the paths of the data files in the
project's assets folder and of the figures in its figures folder, wherever a
program is run from.


@author: Mark Crowe

@url: <https://www.github.com/a00349034/titanic-matplotlib-dv-py/>
"""

import os

TITANIC_DATA_FILE_NAME = "titanic2.csv"


def get_cleaned_file_path(data_file_path: str, exercise_name: str) -> str:
    """
    Name an exercise's cleaned file: the data file's name with the exercise
    and "-cleaned" added, so titanic2.csv gives titanic2-ex1-cleaned.csv for
    Exercise 1.

    :param data_file_path: The Titanic CSV file.
    :param exercise_name: The exercise the cleaned file is for, such as ex1.
    :return: The path of its cleaned copy, beside it.
    """
    data_file_root, extension = os.path.splitext(data_file_path)
    return f"{data_file_root}-{exercise_name}-cleaned{extension}"


def make_file_directory(file_path: str) -> None:
    """
    Make the folder a file is saved in, if it isn't there.

    :param file_path: The path of the file to be saved.
    """
    os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)


def get_project_directory() -> str:
    """
    Get the project's root directory: the folder above src, wherever the
    program is run from.

    :return: The path of the project directory.
    """
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_data_directory() -> str:
    """
    Get the project's data directory: its assets folder.

    :return: The path of the assets folder.
    """
    return os.path.join(get_project_directory(), "assets")


def get_output_directory() -> str:
    """
    Get the project's output directory: its figures folder.

    :return: The path of the figures folder.
    """
    return os.path.join(get_project_directory(), "figures")


def get_csv_file_path(file_name: str = TITANIC_DATA_FILE_NAME) -> str:
    """
    Get the path of a CSV file in the data directory.

    :param file_name: The CSV file's name: titanic2.csv or net-data.csv.
    :return: The path of the CSV file.
    """
    return os.path.join(get_data_directory(), file_name)


def get_output_file_path(file_name: str) -> str:
    """
    Get the path of a figure in the output directory.

    :param file_name: The figure's file name, such as titanic1.png.
    :return: The path of the figure.
    """
    return os.path.join(get_output_directory(), file_name)
