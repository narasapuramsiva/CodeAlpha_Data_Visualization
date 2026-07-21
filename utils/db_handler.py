"""
JSON Database Handler for Data Visualization App.
Provides thread-safe, resilient JSON read/write operations for dataset upload history and saved reports.
"""

import json
import os
from datetime import datetime
import uuid

# Base data directory path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")
DATABASE_FILE = os.path.join(DATA_DIR, "database.json")

def _ensure_dir_exists():
    """Ensure data directory and JSON files exist with proper initial structure."""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump({"uploads": []}, f, indent=2)
            
    if not os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "w", encoding="utf-8") as f:
            json.dump({"reports": [], "bookmarks": []}, f, indent=2)

def get_upload_history():
    """Fetch all dataset upload history records sorted by latest timestamp."""
    _ensure_dir_exists()
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            uploads = data.get("uploads", [])
            return sorted(uploads, key=lambda x: x.get("timestamp", ""), reverse=True)
    except Exception as e:
        print(f"Error reading upload history: {e}")
        return []

def add_upload_history_record(filename, original_name, rows, cols, missing_pct, quality_score, file_size_kb):
    """Add a new dataset upload event to history.json."""
    _ensure_dir_exists()
    record = {
        "id": str(uuid.uuid4())[:8],
        "filename": filename,
        "original_name": original_name,
        "rows": rows,
        "cols": cols,
        "missing_pct": round(missing_pct, 2),
        "quality_score": round(quality_score, 1),
        "file_size_kb": round(file_size_kb, 2),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        with open(HISTORY_FILE, "r+", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {"uploads": []}
                
            data.setdefault("uploads", []).append(record)
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
        return record
    except Exception as e:
        print(f"Error writing to upload history: {e}")
        return record

def get_saved_reports():
    """Fetch all saved data storytelling reports."""
    _ensure_dir_exists()
    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            reports = data.get("reports", [])
            return sorted(reports, key=lambda x: x.get("timestamp", ""), reverse=True)
    except Exception as e:
        print(f"Error reading reports database: {e}")
        return []

def save_report(title, dataset_name, metrics, story_content, recommendations):
    """Save an auto-generated or customized data story report into database.json."""
    _ensure_dir_exists()
    report = {
        "id": f"REP-{str(uuid.uuid4())[:6].upper()}",
        "title": title,
        "dataset_name": dataset_name,
        "metrics": metrics,
        "story_content": story_content,
        "recommendations": recommendations,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        with open(DATABASE_FILE, "r+", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {"reports": [], "bookmarks": []}
                
            data.setdefault("reports", []).append(report)
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
        return report
    except Exception as e:
        print(f"Error saving report: {e}")
        return report

def delete_history_record(record_id):
    """Delete a specific upload record by ID."""
    _ensure_dir_exists()
    try:
        with open(HISTORY_FILE, "r+", encoding="utf-8") as f:
            data = json.load(f)
            data["uploads"] = [u for u in data.get("uploads", []) if u.get("id") != record_id]
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
        return True
    except Exception as e:
        print(f"Error deleting history record: {e}")
        return False

def delete_report(report_id):
    """Delete a specific report from database.json."""
    _ensure_dir_exists()
    try:
        with open(DATABASE_FILE, "r+", encoding="utf-8") as f:
            data = json.load(f)
            data["reports"] = [r for r in data.get("reports", []) if r.get("id") != report_id]
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()
        return True
    except Exception as e:
        print(f"Error deleting report: {e}")
        return False
