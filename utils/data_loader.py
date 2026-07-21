"""
Data Loader Utility for Data Visualization App.
Handles reading CSV and Excel files, managing uploaded datasets, and providing built-in sample datasets.
"""

import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
DATA_DIR = os.path.join(BASE_DIR, "data")

def ensure_directories():
    """Ensure upload and data directories exist."""
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)

def load_dataset(file_source, filename=None):
    """
    Loads dataset from an uploaded Streamlit file buffer, file path, or sample dataset.
    Returns: (df: pd.DataFrame or None, file_size_kb: float, error_msg: str or None)
    """
    ensure_directories()
    
    if file_source is None:
        return None, 0.0, "No file source provided."
        
    try:
        # Case 1: Uploaded file object from st.file_uploader
        if hasattr(file_source, "name") and hasattr(file_source, "read"):
            file_name = file_source.name
            file_bytes = file_source.getvalue()
            file_size_kb = len(file_bytes) / 1024.0
            
            # Save file to uploads folder
            save_path = os.path.join(UPLOADS_DIR, file_name)
            with open(save_path, "wb") as f:
                f.write(file_bytes)
                
            if file_name.endswith('.csv'):
                # Try common encodings
                df = None
                for encoding in ['utf-8', 'latin1', 'cp1252', 'iso-8859-1']:
                    try:
                        file_source.seek(0)
                        df = pd.read_csv(file_source, encoding=encoding)
                        break
                    except (UnicodeDecodeError, pd.errors.ParserError):
                        continue
                if df is None:
                    return None, file_size_kb, "Failed to parse CSV file with standard encodings."
            elif file_name.endswith(('.xlsx', '.xls')):
                try:
                    df = pd.read_excel(file_source, engine='openpyxl')
                except Exception as ex:
                    return None, file_size_kb, f"Error reading Excel file: {str(ex)}"
            else:
                return None, file_size_kb, "Unsupported file format. Please upload a CSV or Excel (.xlsx) file."

        # Case 2: File path string
        elif isinstance(file_source, str) and os.path.exists(file_source):
            file_size_kb = os.path.getsize(file_source) / 1024.0
            if file_source.endswith('.csv'):
                df = pd.read_csv(file_source)
            elif file_source.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_source, engine='openpyxl')
            else:
                return None, file_size_kb, "Unsupported file format."
        else:
            return None, 0.0, "Invalid file format or path."

        if df is None or df.empty:
            return None, file_size_kb, "The dataset appears to be empty."

        # Clean column names (strip whitespace)
        df.columns = [str(col).strip() for col in df.columns]

        return df, file_size_kb, None

    except Exception as e:
        return None, 0.0, f"Error loading dataset: {str(e)}"

def get_sample_dataset(sample_name="Sales Performance"):
    """Returns a pre-loaded sample dataframe for quick testing."""
    ensure_directories()
    
    if sample_name == "Sales Performance":
        csv_path = os.path.join(DATA_DIR, "sales_sample.csv")
        if os.path.exists(csv_path):
            df, size, err = load_dataset(csv_path)
            if df is not None:
                return df, "sales_sample.csv"
                
    # HR & Employee Analytics sample generated dynamically if file missing
    excel_path = os.path.join(DATA_DIR, "employee_sample.xlsx")
    if os.path.exists(excel_path):
        df, size, err = load_dataset(excel_path)
        if df is not None:
            return df, "employee_sample.xlsx"

    # Synthetic sample fallback
    np.random.seed(42)
    n = 100
    df_synthetic = pd.DataFrame({
        "Employee_ID": [f"EMP-{100+i}" for i in range(n)],
        "Department": np.random.choice(["Engineering", "Sales", "Marketing", "HR", "Finance"], n),
        "Age": np.random.randint(22, 60, n),
        "Salary": np.random.randint(45000, 140000, n),
        "Years_Experience": np.random.randint(1, 25, n),
        "Performance_Rating": np.random.choice(["Exceeds", "Meets", "Needs Improvement"], n, p=[0.25, 0.65, 0.10]),
        "Satisfaction_Score": np.round(np.random.uniform(2.5, 5.0, n), 2)
    })
    return df_synthetic, "synthetic_employee_sample.csv"
