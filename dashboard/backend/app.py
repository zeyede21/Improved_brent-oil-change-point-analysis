import os
import pandas as pd
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

def _read_csv_rename(path, renames):
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    # case-insensitive rename
    lower_map = {c.lower(): c for c in df.columns}
    for want, alts in renames.items():
        for alt in ([want] + alts):
            if alt.lower() in lower_map:
                df = df.rename(columns={lower_map[alt.lower()]: want})
                break
    return df

@app.route("/")
def home():
    return {"message": "Brent Oil Change Point API is running!"}

@app.route("/api/price")
def price():
    df = _read_csv_rename(
        os.path.join(RAW_DIR, "brent_oil.csv"),
        {"date": ["Date"], "price": ["Price", "Close", "Value"]}
    )
    if df is None:
        return jsonify({"error": "data/raw/brent_oil.csv not found"}), 404
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["date", "price"])
    return jsonify(df.to_dict(orient="records"))

@app.route("/api/returns")
def returns():
    df = _read_csv_rename(
        os.path.join(PROCESSED_DIR, "returns.csv"),
        {"date": ["Date"], "return": ["log_return", "ret", "LogReturn"]}
    )
    if df is None:
        return jsonify({"error": "data/processed/returns.csv not found"}), 404
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["date", "return"])
    return jsonify(df.to_dict(orient="records"))

@app.route("/api/change_points")
def change_points():
    df = _read_csv_rename(
        os.path.join(PROCESSED_DIR, "change_points.csv"),
        {"date": ["Date", "cp_date", "tau_date"], "label": ["label"], "score": ["score"]}
    )
    if df is None:
        return jsonify({"error": "data/processed/change_points.csv not found"}), 404
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["date"])
    return jsonify(df.to_dict(orient="records"))

@app.route("/api/model_summary")
def model_summary():
    path = os.path.join(PROCESSED_DIR, "model_summary.csv")
    if not os.path.exists(path):
        return jsonify({"error": "data/processed/model_summary.csv not found"}), 404
    return jsonify(pd.read_csv(path).to_dict(orient="records"))

@app.route("/api/events")
def events():
    df = _read_csv_rename(
        os.path.join(PROCESSED_DIR, "events.csv"),
        {"date": ["Date", "event_date"], "event": ["Event", "description"]}
    )
    if df is None:
        # empty list is friendlier for UI
        return jsonify([])
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["date"])
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
