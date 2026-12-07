
# Source

![md] [Back to the readme][readme]

How the programs fit together: one program per exercise, a shared ![py] [`support.py`][support-py] for the project's files, and ![py] [`exercise.py`][exercise-py] to run them all.

**Contents:** [Modules](#modules) · [How each program works](#how-each-program-works) · [Where they differ](#where-they-differ) · [Running and importing](#running-and-importing)

<!-- Link references -->

[readme]: <../readme.md>
[exercise-1]: <../readme.md#exercise-1-box-plots-of-ages-of-survivors-and-non-survivors>
[exercise-2]: <../readme.md#exercise-2-pie-charts-of-survival>
[exercise-3]: <../readme.md#exercise-3-additional-visualisations>
[exercise-4]: <../readme.md#exercise-4-stack-bar-charts>
[part-2]: <../readme.md#part-2-network-intrusions-dataset>
[assets]: <../assets/>
[figures]: <../figures/>
[titanic2-md]: <../assets/titanic2.md>
[titanic2-ex1-cleaned-md]: <../assets/titanic2-ex1-cleaned.md>
[notebook]: <../matplotlib_exercises_solutions.ipynb>
[exercise-py]: <exercise.py>
[support-py]: <support.py>
[titanic1-py]: <mpl_titanic1.py>
[titanic2-py]: <mpl_titanic2.py>
[titanic3-py]: <mpl_titanic3.py>
[titanic4-py]: <mpl_titanic4.py>
[net-viz-py]: <mpl_net_viz.py>

---

## Modules

| Module                                 | Does                                                                           | Entry function             |
|----------------------------------------|--------------------------------------------------------------------------------|----------------------------|
| ![py] [`mpl_titanic1.py`][titanic1-py] | [Exercise 1][exercise-1]: box plots of the ages of survivors and non-survivors | ![method] `exercise_one`   |
| ![py] [`mpl_titanic2.py`][titanic2-py] | [Exercise 2][exercise-2]: pie charts of survival                               | ![method] `exercise_two`   |
| ![py] [`mpl_titanic3.py`][titanic3-py] | [Exercise 3][exercise-3]: a pie chart, bar chart, histogram and scatter plot   | ![method] `exercise_three` |
| ![py] [`mpl_titanic4.py`][titanic4-py] | [Exercise 4][exercise-4]: stacked bar charts                                   | ![method] `exercise_four`  |
| ![py] [`mpl_net_viz.py`][net-viz-py]   | [Part 2][part-2]: eight visualisations of the network intrusions data          | ![method] `part_two`       |
| ![py] [`support.py`][support-py]       | The project's files: the Titanic file name and every path                      | -                          |
| ![py] [`exercise.py`][exercise-py]     | Runs all five, one after another                                               | ![method] `main`           |

![py] [`support.py`][support-py] holds no exercise code. It knows where things are:

| Name                              | Gives                                                                                    |
|-----------------------------------|------------------------------------------------------------------------------------------|
| ![field] `TITANIC_DATA_FILE_NAME` | ![csv] [`titanic2.csv`][titanic2-md]                                                     |
| ![method] `get_project_directory` | The project folder, one above `src`                                                      |
| ![method] `get_data_directory`    | ![folder] [`assets/`][assets]                                                            |
| ![method] `get_output_directory`  | ![folder] [`figures/`][figures]                                                          |
| ![method] `get_csv_file_path`     | A data file's path in ![folder] [`assets/`][assets]                                      |
| ![method] `get_output_file_path`  | A figure's path in ![folder] [`figures/`][figures]                                       |
| ![method] `get_cleaned_file_path` | An exercise's cleaned copy: ![csv] [`titanic2-ex1-cleaned.csv`][titanic2-ex1-cleaned-md] |
| ![method] `make_file_directory`   | Makes the folder a file is saved in, if it isn't there                                   |

---

## How each program works

Every program has the same shape:

1. `main()` gets the data file's path and the figure's path from ![py] [`support.py`][support-py].
2. It calls the entry function, such as `exercise_one(data_file_path, output_file_path)`.
3. A load function reads the CSV by splitting lines (no `csv` module) and returns the data.
4. A build function takes that data and returns the figure.
5. The figure is saved, then shown.

> [!NOTE]
> The figure is saved before it's shown. A figure too big for the screen, such as [Part 2][part-2]'s 18" × 30", is shrunk to fit its window, and saving after showing would save it shrunk.

---

## Where they differ

| Program                  | Difference                                                                                                                                                                |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Exercise 1][exercise-1] | Needs valid ages only. It makes its own cleaned file, ![csv] [`titanic2-ex1-cleaned.csv`][titanic2-ex1-cleaned-md] (Survived and Age), if it isn't there, then reads that |
| [Exercise 3][exercise-3] | Its pie and bar charts count every passenger, so it reads the original ![csv] [`titanic2.csv`][titanic2-md] and skips a blank age with `if age:`                          |
| [Part 2][part-2]         | It builds its own paths instead of using ![py] [`support.py`][support-py]                                                                                                 |

---

## Running and importing

![py] [`support.py`][support-py] builds full paths from where the programs are, so they run from any folder. From the project folder:

```powershell
python src/exercise.py
```

```powershell
python src/mpl_titanic1.py
```

Each entry function can be imported and called with any data and output paths. The ![ipynb] [notebook][notebook] does this, after adding `src` to the import path.

![md] [Back to the readme][readme]

<!-- Icons: start -->

[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[field]: https://the-moodler.github.io/assets/v/latest/file-icons/f/file-16.png
[folder]: https://the-moodler.github.io/assets/v/latest/file-icons/f/folder-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[method]: https://the-moodler.github.io/assets/v/latest/file-icons/f/file-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png

<!-- Icons: end -->
