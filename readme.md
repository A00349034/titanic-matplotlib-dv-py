# Data Visualisation with Matplotlib

| File        | ![pdf] [matplotlib-exercises][o-link] | [![moodle]][m-link] |
|-------------|---------------------------------------|---------------------|
| **Created** | Nov 18, 2026 - 12:52:30               |                     |

**Solutions:** ![py] [`mpl_titanic1.py`][titanic1-py], ![py] [`mpl_titanic2.py`][titanic2-py], ![py] [`mpl_titanic3.py`][titanic3-py], ![py] [`mpl_titanic4.py`][titanic4-py], ![py] [`mpl_net_viz.py`][net-viz-py], ![ipynb] [`matplotlib_exercises_solutions.ipynb`][notebook]

<!-- Link references -->

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=928491>
[o-link]: <docs/matplotlib-exercises.pdf>

[titanic2]: <assets/titanic2.md>
[net-data]: <assets/net-data.md>
[titanic1-py]: <src/mpl_titanic1.py>
[titanic2-py]: <src/mpl_titanic2.py>
[titanic3-py]: <src/mpl_titanic3.py>
[titanic4-py]: <src/mpl_titanic4.py>
[net-viz-py]: <src/mpl_net_viz.py>

[exercise-py]: <src/exercise.py>
[notebook]: <matplotlib_exercises_solutions.ipynb>
[requirements]: <requirements.txt>
[requirements-notebook]: <requirements-notebook.txt>
[editors]: <docs/editors.md>

[python-downloads]: <https://www.python.org/downloads/>
[python-3-9]: <https://www.python.org/downloads/release/python-390/>
[python-3-13-9]: <https://www.python.org/downloads/release/python-3139/>
[matplotlib]: <https://pypi.org/project/matplotlib/>
[matplotlib-3-9]: <https://pypi.org/project/matplotlib/3.9.0/>
[matplotlib-3-10-6]: <https://pypi.org/project/matplotlib/3.10.6/>
[jupyter-notebook]: <https://pypi.org/project/notebook/>
[notebook-7]: <https://pypi.org/project/notebook/7.0.0/>
[author]: <https://www.github.com/a00349034/>

---

## Getting Started

### Folders

| Folder                           | Holds                                                                                  |
|----------------------------------|----------------------------------------------------------------------------------------|
| ![folder] [`assets/`](assets/)   | The data files the programs read, with markdown copies                                 |
| ![docs-folder] [`docs/`](docs/)  | The exercise sheet, its reference images and the ![md] [editor setup][editors]         |
| ![folder] [`figures/`](figures/) | The PNGs the programs save                                                             |
| ![folder] [`src/`](src/)         | The programs: one per exercise, and ![py] [`exercise.py`][exercise-py] to run them all |

The notebook, ![ipynb] [`matplotlib_exercises_solutions.ipynb`][notebook], imports the programs from ![folder] [`src/`](src/) and runs one per cell.

### Requirements

| Requirement                                 | Version                                                                 | Needed for                                                                 |
|---------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------|
| ![url] [Python][python-downloads]           | [3.9][python-3-9] or later (built with [3.13.9][python-3-13-9])         | Everything                                                                 |
| ![url] [matplotlib][matplotlib]             | [3.9][matplotlib-3-9] or later (built with [3.10.6][matplotlib-3-10-6]) | The programs (![txt] [`requirements.txt`][requirements])                   |
| ![url] [Jupyter Notebook][jupyter-notebook] | [7][notebook-7] or later                                                | The notebook (![txt] [`requirements-notebook.txt`][requirements-notebook]) |

Install them from the project folder:

```shell
python -m pip install -r requirements.txt
python -m pip install -r requirements-notebook.txt
```

The second line is only needed for the notebook. It installs matplotlib too.

### Editors

Built with VS Code. For more information about editors, see ![md] [Editors][editors].

### Running

Run every exercise from the project folder:

```shell
python src/exercise.py
```

Each figure opens in a window. Close it to save its PNG to ![folder] [`figures/`](figures/) and move on to the next. To run one exercise, run its own file, for example `python src/mpl_titanic1.py`.

> [!TIP]
> The programs find ![folder] [`assets/`](assets/) and ![folder] [`figures/`](figures/) from their own location, so they run from any folder.

For the ![ipynb] [notebook][notebook], open it in VS Code and choose **Run All**, or start it in the browser:

```shell
jupyter notebook matplotlib_exercises_solutions.ipynb
```

---

## Part 1: Visualising the Titanic Data Set

### Exercise 1: Box Plots of Ages of Survivors and Non-Survivors

The file ![csv] [`titanic2.csv`][titanic2] contains a modified version of the Titanic dataset, with some of the unnecessary columns removed. The following is an excerpt:

| Survived | Pclass | Name                                                  |   Sex    |  Age |      Fare | Embarked |
|:--------:|:------:|-------------------------------------------------------|:--------:|-----:|----------:|:--------:|
|   `0`    |  `3`   | `Braund; Mr. Owen Harris`                             |  `male`  | `22` |  `7.2500` |   `S`    |
|   `1`    |  `1`   | `Cumings; Mrs. John Bradley (Florence Briggs Thayer)` | `female` | `38` | `71.2833` |   `C`    |
|   `1`    |  `3`   | `Heikkinen; Miss. Laina`                              | `female` | `26` |  `7.9250` |   `S`    |
|   `1`    |  `1`   | `Futrelle; Mrs. Jacques Heath (Lily May Peel)`        | `female` | `35` | `53.1000` |   `S`    |
|   `0`    |  `3`   | `Allen; Mr. William Henry`                            |  `male`  | `35` |  `8.0500` |   `S`    |
|   `0`    |  `3`   | `Moran; Mr. James`                                    |  `male`  |      |  `8.4583` |   `Q`    |
|   `0`    |  `1`   | `McCarthy; Mr. Timothy J`                             |  `male`  | `54` | `51.8625` |   `S`    |
|   `0`    |  `3`   | `Palsson; Master. Gosta Leonard`                      |  `male`  |  `2` | `21.0750` |   `S`    |
|   `1`    |  `3`   | `Johnson; Mrs. Oscar W (Elisabeth Vilhelmina Berg)`   | `female` | `27` | `11.1333` |   `S`    |

The Python program ![py] [`mpl_titanic1.py`][titanic1-py] reads the data file and creates a dictionary `ages_by_survival` which contains a list of the ages of the passengers who died, and a list of the ages of the passengers who survived:

| Key        | Type   |  Size | Value                                                        |
|------------|--------|------:|--------------------------------------------------------------|
| `died`     | `list` | `424` | `[22.0, 35.0, 54.0, 2.0, 20.0, 39.0, 14.0, 2.0, 31.0, ...]`  |
| `survived` | `list` | `290` | `[38.0, 26.0, 35.0, 27.0, 14.0, 4.0, 58.0, 55.0, 34.0, ...]` |

Modify the program so that it displays box-plots of the ages for those who survived, and those who died:

![Age Comparison of Survivors vs Non-Survivors](docs/images/exercise-1-box-plots-of-ages.png)

1. Create the figure `fig` and axes `ax` using `plt.subplots()`

2. Set the title of the visualisation

3. Set the label for the y-axis

4. Display horizontal grid-lines using `ax.grid(axis="y")`

5. Display multiple box plots using the `ages_by_survival` dictionary

   ```py
   ax.boxplot(ages_by_survival.values(), tick_labels=ages_by_survival.keys(), showmeans=True, meanline=True)
   ```

6. Show the visualisation

7. Save the figure

### Exercise 2: Pie Charts of Survival

The Python program ![py] [`mpl_titanic2.py`][titanic2-py] reads the data file and creates three dictionaries representing the categorisation of the 342 passengers who survived:

| Name                 | Type   | Size | Value                        |
|----------------------|--------|-----:|------------------------------|
| `survival_by_gender` | `dict` |  `2` | `{'female':233, 'male':109}` |
| `survival_by_pclass` | `dict` |  `3` | `{'1':136, '3':119, '2':87}` |
| `survival_by_port`   | `dict` |  `3` | `{'C':93, 'S':217, 'Q':30}`  |

Modify the program so that it displays pie charts representing the proportions of each of the categories for the survivors:

![Survivors by Gender, by Passenger Class and by Port of Embarkation](docs/images/exercise-2-pie-charts-of-survivors.png)

1. Create a Figure `fig` and Axes `axs` which can show the three plots in a single row:

   ```py
   fig, axs = plt.subplots(1, 3, figsize=(15,10))
   ```

   `(1, 3)` means 1 row and 3 columns. If you want 3 rows and 1 column, use `subplots(3)`  
   `figsize=(15,10)` specifies that the figure should be 15 inches wide and 10 inches high

   You can set a title for the figure using `fig.suptitle(text)`

   You'll refer to the 3 plots as `axs[0]`, `axs[1]` and `axs[2]`

   ![The three axes ax[0], ax[1] and ax[2]](docs/images/exercise-2-three-axes-in-a-row.png)

2. For each of the 3 pie charts:

   - (a) Set the title of the visualisation

   - (b) Display the pie chart using the corresponding dictionary, for example

     ```py
     ax[0].pie(survival_by_gender.values(), labels=survival_by_gender.keys(), autopct="%.0f%%")
     ```

3. Show the visualisations

4. Save the figure

### Exercise 3: Additional Visualisations

The Python program ![py] [`mpl_titanic3.py`][titanic3-py] reads the data file and creates the following data structures:

| Name            | Type   |  Size | Value                                                               |
|-----------------|--------|------:|---------------------------------------------------------------------|
| `ages_list`     | `list` | `714` | `[22.0, 38.0, 26.0, 35.0, 35.0, 54.0, 2.0, 27.0, 14.0, 4.0, ...]`   |
| `fares_list`    | `list` | `714` | `[7.25, 71.2833, 7.925, 53.1, 8.05, 51.8625, 21.075, 11.1333, 30.0` |
| `pclass_dict`   | `dict` |   `3` | `{'1':216, '2':184, '3':491}`                                       |
| `survival_dict` | `dict` |   `2` | `{'survived':342, 'died':549}`                                      |

Modify the program so that it displays the following visualisations in a single figure:

![Survival Rate, Passenger Numbers by Class, Histogram of Ages and Scatter Plot of Fare vs Age](docs/images/exercise-3-pie-bar-histogram-scatter.png)

1. Create the figure `fig` and axes `axs` using `plt.subplots(2,2)`

   The variable `axs` should allow 4 visualisations to be displayed in a 2 x 2 grid.

2. For each of the visualisations:

   - (a) Set the title, x-axis label and y-axis label of the visualisation

   - (b) Add grid lines as appropriate, e.g. `ax[0,1].grid(axis="y")` `ax[1,1].grid(axis="both")`

   - (c) Display the visualisation using its row and column number, e.g. `axs[0,0]`

   Pie chart:

   ```py
   axs[0,0].pie(survival_dict.values(), labels=survival_dict.keys(), autopct="%.0f%%")
   ```

   Bar chart:

   ```py
   axs[0,1].bar(pclass_dict.keys(), pclass_dict.values())
   ```

   Histogram:

   ```py
   bins = range(0, int(max(ages_list))+10, 10)
   axs[1,0].hist(ages_list, bins, edgecolor="black")
   ```

   Scatter plot:

   ```py
   axs[1,1].scatter(x=ages_list, y=fares_list, marker=".", s=2)
   ```

3. Show the visualisations

4. Save the figure

### Exercise 4: Stack Bar Charts

The Python program ![py] [`mpl_titanic4.py`][titanic4-py] reads the data file and creates the following data structures:

| Name                      | Type   | Size | Value                                           |
|---------------------------|--------|-----:|-------------------------------------------------|
| `died_by_class_list`      | `list` |  `3` | `[80, 97, 372]`                                 |
| `died_by_gender_list`     | `list` |  `2` | `[81, 468]`                                     |
| `survival_by_gender`      | `dict` |  `2` | `{'female':[81, 233], 'male':[468, 109]}`       |
| `survival_by_pclass`      | `dict` |  `3` | `{'1':[80, 136], '2':[97, 87], '3':[372, 119]}` |
| `survived_by_class_list`  | `list` |  `3` | `[136, 87, 119]`                                |
| `survived_by_gender_list` | `list` |  `2` | `[233, 109]`                                    |

Modify the program so that it displays the following stacked bar charts in a single figure:

![Survival by Class and Survival by Gender](docs/images/exercise-4-stacked-bar-charts.png)

1. Create the figure `fig` and axes `axs` using `plt.subplots(????)`

   The variable `axs` should allow 1 visualisations to be displayed in a 1 x 2 grid (1 row, 2 columns) with a figure size of 10" by 5".

2. For both of the visualisations, set the title, x-axis label and y-axis label

3. For the first stacked bar chart:

   - (a) Display a bar chart of the number of passengers in each passenger class who survived, with a label and assign to a variable:

     ```py
     pclass_survived = axs[0].bar(survival_by_pclass.keys(), survived_by_class_list, label="Survived")
     ```

   - (b) Display a bar chart of the number of passengers in each passenger class who died, with a label and with the bottom of the bars set to the top of the bars from part (a), and assign to a variable:

     ```py
     pclass_died = axs[0].bar(survival_by_pclass.keys(), died_by_class_list, label="Died", bottom=survived_by_class_list)
     ```

   - (c) Display a legend using the bar charts from (a) and (b):

     ```py
     axs[0].legend(handles=[pclass_survived,pclass_died])
     ```

4. Repeat Step 3 for the passengers by gender, using the corresponding data structures.

5. Show the visualisations

6. Save the figure

## Part 2: Network Intrusions Dataset

The file ![csv] [`net-data.csv`][net-data] is a comma-separated values file containing network traffic data for analyzing and detecting various types of network intrusions and malicious activities over a 10 minute period. The following is an extract:

| Minute | Protocol   |   Duration | sPackets | rPackets |   Type   |
|-------:|:-----------|-----------:|---------:|---------:|:--------:|
|    `0` | `ARP`      | `0.000003` |      `3` |      `0` | `Normal` |
|    `0` | `LLDP`     | `0.000001` |      `1` |      `0` | `Normal` |
|    `0` | `IPV4-TCP` | `0.478650` |     `40` |     `30` | `Normal` |
|    `0` | `IPV4-TCP` | `0.499777` |     `16` |     `22` | `Normal` |
|    `0` | `IPV4-TCP` | `0.499604` |     `10` |     `20` | `Normal` |
|    `0` | `IPV4-2`   | `0.002299` |      `4` |      `0` | `Normal` |

Each line of the file is associated with a specific network event. The column headings are:

- **Minute:** The minute number associated with the event, from 0 to 9.

- **Protocol:** The network protocol associated with the event, e.g. ARP, IPv4-TCP

- **Duration:** The duration of the event in seconds.

- **sPackets:** The number of packets sent during the event.

- **rPackets:** The number of packets received during the event.

- **Type:** The event type, e.g. BAD-SSH, GOOD-SSH, Normal.

The program ![py] [`mpl_net_viz.py`][net-viz-py] retrieves the data and provides the following data structures:

| Name                | Type   |   Size | Value                                                                        |
|---------------------|--------|-------:|------------------------------------------------------------------------------|
| `avg_rPackets_list` | `list` |   `10` | `[21.462395543175486, 23.994520547945207, 21.48796498905908, 21.4037122 ...` |
| `avg_sPackets_list` | `list` |   `10` | `[18.69359331476323, 20.446575342465753, 18.38293216630197, 18.18793503 ...` |
| `duration_list`     | `list` | `3989` | `[3e-06, 1e-06, 0.47865, 0.499777, 0.499604, 0.002299, 0.000283, 6e-06, ...` |
| `event_type_dict`   | `dict` |    `6` | `{'Normal':1296, 'BAD-MITM':213, 'BAD-MISCONF':733, 'BAD-SSH':1556, 'GO ...` |
| `events_dict`       | `dict` |   `10` | `{'0':359, '1':365, '2':457, '3':431, '4':393, '5':386, '6':385, '7':38 ...` |
| `protocol_dict`     | `dict` |    `5` | `{'ARP':323, 'LLDP':59, 'IPV4-TCP':3383, 'IPV4-2':188, 'IPV4-UDP':36}`       |
| `rPackets_list`     | `list` | `3989` | `[0.0, 0.0, 30.0, 22.0, 20.0, 0.0, 1.0, 0.0, 24.0, 32.0, ...]`               |
| `sPackets_list`     | `list` | `3989` | `[3.0, 1.0, 40.0, 16.0, 10.0, 4.0, 1.0, 3.0, 32.0, 16.0, ...]`               |

Modify the program to visualise the data, as follows. You may assume that `matplotlib.pyplot` has been imported as `plt`. You may not import anything else.

### (a) The Figure

Using the *object-oriented syntax* for matplotlib, create a figure and an axes which will contain 8 visualisations in 4 rows and 2 columns, with dimensions 18" x 30", and display a title for the figure.

### (b) The Visualisations

Create the following visualisations, with appropriate titles and labels, and display them in the figure:

- A line plot showing the number of network events each minute using `events_dict`.

- A histogram of the event durations using `duration_list`, using appropriate bins (intervals).

- A pie chart of the frequencies of the event types using `event_type_dict`, displaying the percentage frequencies.

- A vertical bar chart of the frequencies of the protocols using `protocol_dict`.

- Box plots of the Sent Packets and Received Packets, displaying the mean lines, using `sPackets_list` and `rPackets_list`, respectively.

- Violin plots of the Sent Packets and Received Packets, displaying the mean lines.

- A scatter plot of the Received Packets versus the Sent Packets, with marker size 2.

- Line plots of the average Sent Packets per minute and Received Packets per minute with a legend, using `avg_sPackets_list` and `avg_rPackets_list`, respectively.

![Network Data: the eight visualisations](docs/images/part-2-network-data-visualisations.png)

---

[Mark Crowe][author]

<!-- Icons: start -->

[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[docs-folder]: https://the-moodler.github.io/assets/v/latest/file-icons/f/folder-16.png
[folder]: https://the-moodler.github.io/assets/v/latest/file-icons/f/folder-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

<!-- Icons: end -->
