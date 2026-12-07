
# Editors

![md] [Back to the readme][readme]

Setting up VS Code or PyCharm for the matplotlib exercises.

**Contents:** [VS Code](#vs-code) · [PyCharm](#pycharm) · [More reading](#more-reading)

<!-- Link references -->

[readme]: <../readme.md>
[sheet]: <matplotlib-exercises.pdf>
[extensions-json]: <../.vscode/extensions.json>
[launch-json]: <../.vscode/launch.json>
[vscode]: <https://code.visualstudio.com/>
[pycharm]: <https://www.jetbrains.com/pycharm/>

---

## VS Code

Built with ![url] [VS Code][vscode]. Opening the project folder offers the extensions recommended in ![json] [`.vscode/extensions.json`][extensions-json].

> [!TIP]
> If the prompt doesn't appear, run **Extensions: Show Recommended Extensions** from the Command Palette (Ctrl+Shift+P).

| Area     | Extension                      | ID                                                 | Used for                              |
|----------|--------------------------------|----------------------------------------------------|---------------------------------------|
| Python   | Python                         | [`ms-python.python`][python]                       | Running the programs                  |
|          | Pylance                        | [`ms-python.vscode-pylance`][pylance]              | Type checking and completion          |
|          | Python Debugger                | [`ms-python.debugpy`][debugpy]                     | Debugging                             |
|          | Pylint                         | [`ms-python.pylint`][pylint]                       | Linting                               |
|          | Black Formatter                | [`ms-python.black-formatter`][black]               | Formatting                            |
|          | isort                          | [`ms-python.isort`][isort]                         | Ordering the imports                  |
|          | autoDocstring                  | [`njpwerner.autodocstring`][autodocstring]         | Sphinx-style docstrings               |
|          | Python Indent                  | [`kevinrose.vsc-python-indent`][python-indent]     | Indenting continuation lines          |
|          | SonarQube for IDE              | [`sonarsource.sonarlint-vscode`][sonarlint]        | Code quality checks                   |
| Jupyter  | Jupyter                        | [`ms-toolsai.jupyter`][jupyter]                    | Running the notebook                  |
|          | Jupyter Notebook Renderers     | [`ms-toolsai.jupyter-renderers`][renderers]        | Showing the figures in the notebook   |
| Markdown | Markdown Preview Enhanced      | [`shd101wyy.markdown-preview-enhanced`][mpe]       | Previewing the readme                 |
|          | Markdown Preview GitHub Styles | [`bierner.markdown-preview-github-styles`][github] | Previewing it as GitHub shows it      |
|          | Markdown All in One            | [`yzhang.markdown-all-in-one`][all-in-one]         | Editing markdown                      |
|          | markdownlint                   | [`davidanson.vscode-markdownlint`][markdownlint]   | Linting markdown                      |
|          | Markdown Table Prettifier      | [`darkriszty.markdown-table-prettify`][prettify]   | Lining up the tables                  |
| CSV      | Rainbow CSV                    | [`mechatroner.rainbow-csv`][rainbow-csv]           | Reading the data files                |
|          | CSV to Markdown Table          | [`phoihos.csv-to-md-table`][csv-to-md]             | Making the data files' markdown copies |
| General  | Code Spell Checker             | [`streetsidesoftware.code-spell-checker`][spell]   | Spell checking                        |
|          | Better Todo Tree               | [`fanaticpythoner.better-todo-tree`][todo-tree]    | Listing TODO comments                 |
|          | Explorer File Filter           | [`mayerwin.explorer-file-filter`][file-filter]     | Finding files in the explorer         |
|          | Path Intellisense              | [`christian-kohler.path-intellisense`][paths]      | Completing file paths                 |
|          | Rewrap                         | [`nifty.nifty-rewrap`][rewrap]                     | Wrapping comments and docstrings      |
|          | GitLens                        | [`eamodio.gitlens`][gitlens]                       | Git history and blame                 |

The **Run and Debug** view (Ctrl+Shift+D) lists the run configurations in ![json] [`.vscode/launch.json`][launch-json]: **All exercises**, one for each exercise and Part 2, and **Current file**. Pick one and press F5.

[python]: <https://marketplace.visualstudio.com/items?itemName=ms-python.python>
[pylance]: <https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance>
[debugpy]: <https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy>
[pylint]: <https://marketplace.visualstudio.com/items?itemName=ms-python.pylint>
[black]: <https://marketplace.visualstudio.com/items?itemName=ms-python.black-formatter>
[isort]: <https://marketplace.visualstudio.com/items?itemName=ms-python.isort>
[autodocstring]: <https://marketplace.visualstudio.com/items?itemName=njpwerner.autodocstring>
[python-indent]: <https://marketplace.visualstudio.com/items?itemName=kevinrose.vsc-python-indent>
[sonarlint]: <https://marketplace.visualstudio.com/items?itemName=sonarsource.sonarlint-vscode>
[jupyter]: <https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter>
[renderers]: <https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter-renderers>
[mpe]: <https://marketplace.visualstudio.com/items?itemName=shd101wyy.markdown-preview-enhanced>
[github]: <https://marketplace.visualstudio.com/items?itemName=bierner.markdown-preview-github-styles>
[all-in-one]: <https://marketplace.visualstudio.com/items?itemName=yzhang.markdown-all-in-one>
[markdownlint]: <https://marketplace.visualstudio.com/items?itemName=davidanson.vscode-markdownlint>
[prettify]: <https://marketplace.visualstudio.com/items?itemName=darkriszty.markdown-table-prettify>
[rainbow-csv]: <https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv>
[csv-to-md]: <https://marketplace.visualstudio.com/items?itemName=phoihos.csv-to-md-table>
[spell]: <https://marketplace.visualstudio.com/items?itemName=streetsidesoftware.code-spell-checker>
[todo-tree]: <https://marketplace.visualstudio.com/items?itemName=fanaticpythoner.better-todo-tree>
[file-filter]: <https://marketplace.visualstudio.com/items?itemName=mayerwin.explorer-file-filter>
[paths]: <https://marketplace.visualstudio.com/items?itemName=christian-kohler.path-intellisense>
[rewrap]: <https://marketplace.visualstudio.com/items?itemName=nifty.nifty-rewrap>
[gitlens]: <https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens>

---

## PyCharm

![url] [PyCharm][pycharm] works too. Open the project folder, then right-click ![folder] [`src`](../src/) and choose **Mark Directory as > Sources Root**, so the imports between the programs resolve.

---

## More reading

| Document                       | About                                      |
|--------------------------------|--------------------------------------------|
| ![md] [readme][readme]         | The exercises, requirements and how to run |
| ![pdf] [Exercise sheet][sheet] | The original matplotlib exercises          |

![md] [Back to the readme][readme]

<!-- Icons: start -->

[folder]: https://the-moodler.github.io/assets/v/latest/file-icons/f/folder-16.png
[json]: https://the-moodler.github.io/assets/v/latest/file-icons/j/json-16.png
[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

<!-- Icons: end -->
