# CSV Data Analyzer 📊

A simple, clean, and beginner-friendly Streamlit web application designed for quick CSV data analysis. This project is ideal for an MCA student's GitHub portfolio, demonstrating fundamental data handling and visualization skills using Python.

## Features ✨

* **Upload CSV:** Easily upload your `.csv` dataset.
* **Data Preview:** View the first 10 rows, check the number of rows/columns, and see column names.
* **Data Analysis:** Get dataset shape, data types, missing values, and summary statistics (`describe()`).
* **Charts:** Create interactive Bar Charts, Line Charts, Histograms, Pie Charts, and Scatter Plots based on selected columns.
* **Search Columns:** Select a column and view its unique values.
* **Download:** Download the CSV file directly from the app after your analysis.

## Technologies Used 🛠️

* **Python**
* **Streamlit** (for the web framework)
* **Pandas** (for data manipulation)
* **Matplotlib** & **Plotly** (for data visualization)

## Installation 💻

To run this project locally on your machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-link>
   cd CSV-Analyzer
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run 🚀

Once the dependencies are installed, you can start the Streamlit server:

```bash
py -m streamlit run app.py
```

The application will open automatically in your default web browser at `http://localhost:8501`.

## Screenshots 📸

*(Add your screenshots here)*
* **Home Page:** `![Home Page](assets/home.png)`
* **Data Analysis:** `![Data Analysis](assets/analysis.png)`
* **Charts:** `![Charts](assets/charts.png)`

---

**Developed by:** [Parth Devaliya]
**GitHub:** [(https://github.com/parthdevaliya12/Streamlit---Analysis)]
