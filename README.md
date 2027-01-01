# Heart Disease Analysis Dashboard

## Project structure

```text
heart-disease/
├── app.py                              # Flask app and dashboard route
├── data_source/
│   └── heart.csv                       # Dataset used by the dashboard
├── metrics/
│   ├── fuzzy_metrics.json              # Fuzzy model evaluation metrics
│   └── random_forest_metrics.json      # Random Forest evaluation metrics
├── models/
│   ├── fuzzy/
│   │   └── fuzzy.ipynb                 # Fuzzy model notebook
│   └── random_forest/
│       └── random_forest.ipynb         # Random Forest notebook
├── services/
│   └── analytic.py                     # Dataset and class-count calculations
├── static/
│   └── css/
│       └── style.css                   # Dashboard styles
├── templates/
│   ├── base.html                       # Shared page layout and navigation
│   ├── components.html                 # Reusable Jinja components
│   ├── dashboard.html                  # Dashboard page and ECharts setup
│   └── fuzzy.html                      # Fuzzy model page template
├── requirements.txt                    # Python dependencies
└── .gitignore
```

## Run the dashboard

Use Python 3.10 or newer. Run each command from the project root, the folder containing `app.py` and `requirements.txt`.

### 1. Create a virtual environment

**macOS or Linux:**

```bash
python3 -m venv .venv
```

**Windows PowerShell:**

```powershell
py -3 -m venv .venv
```

### 2. Activate the virtual environment

**macOS or Linux:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell does not allow activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### 3. Install the dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Start Flask

```bash
python app.py
```

Open <http://127.0.0.1:5000> in a browser. The service status endpoint is <http://127.0.0.1:5000/health>.

When finished, leave the virtual environment with:

```bash
deactivate
```

## Dashboard data

The dashboard reads `data_source/heart.csv` for raw records, unique records, duplicate rows, missing values, and counts for each `target` class. It reads model scores from the JSON files in `metrics/`. The Random Forest and fuzzy notebook final cells write those JSON files when run.

The dashboard only needs the CSV and metric JSON files to run; it does not load the trained model objects. The notebooks are for model training and evaluation. Before running a notebook, check its dataset-loading cell and point it to `data_source/heart.csv` if its existing path does not match this project layout.

Font Awesome icons and ECharts are loaded from CDNs, so a network connection is needed for those assets to appear in the browser.
