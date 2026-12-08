# Students Performance Analyzer

An interactive Streamlit dashboard for exploring how students perform in math, reading and writing exams. Made for the *Software Development Tools* and *Introduction to Programming* courses (Assignment 5: AI Code Exercise Project).

**Author:** Fatemeh Khodabandeloo

## What the application does

The app loads a dataset of 1000 students and lets the user:

- see key numbers (number of students, average scores) and a preview of the data
- see summary statistics and the distribution of each score as a histogram
- filter students by gender, test preparation course and average score range
- compare two scores in an interactive scatter plot

## Pages

| Page | File | What it shows |
|---|---|---|
| Home | `app.py` | Summary cards and a 10-row preview table |
| Overview | `pages/1_Overview.py` | Summary statistics table and a histogram. The user chooses which score to display. |
| Explore | `pages/2_Explore.py` | Sidebar filters (gender, test preparation, average score range), a scatter plot of two chosen scores and the filtered table |

## Dataset

*Students Performance in Exams* from Kaggle (1000 students). Columns: gender, race/ethnicity, parental level of education, lunch type, test preparation course, and math, reading and writing scores.
The file is included in the repository: `data/StudentsPerformance.csv`.

## How it works

1. `utils/data_loader.py` reads the CSV with pandas, cleans the column names (lowercase, underscores instead of spaces and slashes) and adds an `average_score` column.
2. The function `load_data()` is cached with `@st.cache_data`, so the file is read only once.
3. Every page imports `load_data()` and builds its own widgets and charts.
4. Streamlit reruns a page from top to bottom whenever the user interacts with a widget. The new value of the widget (for example the selected score) is used to rebuild the chart.
5. Streamlit finds the files in the `pages/` folder automatically and creates the sidebar menu.

## Project structure

```
students_performance_analyzer/
├── app.py                  # Home page and entry point
├── pages/
│   ├── 1_Overview.py       # Statistics and histogram
│   └── 2_Explore.py        # Filters and scatter plot
├── utils/
│   ├── __init__.py         # Makes utils a Python package
│   └── data_loader.py      # Reading, cleaning and caching the data
├── data/
│   └── StudentsPerformance.csv
├── requirements.txt        # Python libraries and versions
├── .gitignore              # Files Git should ignore (.venv, caches)
└── README.md
```

## Technologies

| Technology | Responsible for |
|---|---|
| Python | The programming language of the whole project |
| Streamlit | The graphical user interface: pages, widgets (select boxes, sliders, multiselects), layout and caching |
| pandas | Reading the CSV, cleaning columns, filtering rows and calculating statistics |
| Plotly Express | Interactive charts (histogram and scatter plot) |
| Git and GitHub | Version control and the project history |

## Installation

Requirements: Python 3.12 or newer (developed with Python 3.14) and Git.

### Windows 11 (PowerShell)

```powershell
git clone https://github.com/FatemehK2/students_performance_analyzer.git
cd students_performance_analyzer
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell says that running scripts is disabled, run this once and try the activation again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

In Command Prompt (cmd), activate the environment with `.venv\Scripts\activate.bat` instead.

### macOS / Linux

```bash
git clone https://github.com/FatemehK2/students_performance_analyzer.git
cd students_performance_analyzer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens in the browser at http://localhost:8501. If Streamlit asks for an email address the first time, just press Enter.

## Usage

1. **Home page:** read the summary cards and the preview table.
2. **Overview:** choose a score in the select box. The histogram updates and shows how many students are in each score range.
3. **Explore:** use the filters in the sidebar. The cards, the scatter plot and the table show only the matching students. Choose different scores for the X and Y axes. If no student matches the filters, a warning is shown.

To stop the app, press `Ctrl+C` in the terminal.

## Notes

The charts show relationships in the data (correlation), not causes. For example, a difference between lunch types does not mean that lunch changes the score.