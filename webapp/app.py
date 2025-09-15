from flask import Flask, render_template, request
import joblib
import os
import numpy as np
import pandas as pd

# ==============================
# Load model & preprocessor
# ==============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "..", "output_model")

model = joblib.load(os.path.join(MODEL_DIR, "xgb_final_model.joblib"))
preprocessor = joblib.load(os.path.join(MODEL_DIR, "preprocessor.joblib"))

# Đọc danh sách cột (bỏ index hoặc giá trị "0")
feature_names = pd.read_csv(
    os.path.join(MODEL_DIR, "feature_names.csv"),
    header=None
).iloc[:, 0].tolist()
feature_names = [f for f in feature_names if f and f != "0"]

app = Flask(__name__)

# ==============================
# Helper: parse input
# ==============================
def parse_numeric(x):
    """Chuyển input thành float, chấp nhận dấu phẩy hoặc chấm"""
    if x is None:
        return np.nan
    x = str(x).strip().replace(",", ".")
    if x == "":
        return np.nan
    try:
        return float(x)
    except:
        return np.nan

# ==============================
# Routes
# ==============================
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    probability = None

    if request.method == "POST":
        # Lấy dữ liệu từ form
        values = [parse_numeric(request.form.get(feat)) for feat in feature_names]

        # Đưa vào DataFrame với đúng thứ tự cột
        X_new = pd.DataFrame([values], columns=feature_names)

        try:
            X_proc = preprocessor.transform(X_new)
            proba = model.predict_proba(X_proc)[0, 1]
            prediction = int(proba >= 0.5)

            if prediction == 1:
                result = "✅ Khách hàng KHẢ NĂNG TỐT (ít rủi ro)"
            else:
                result = "⚠️ Khách hàng NGUY CƠ XẤU (rủi ro cao)"
            probability = f"{proba*100:.2f}%"
        except Exception as e:
            result = f"Lỗi khi xử lý dữ liệu: {str(e)}"

    return render_template("index.html", feature_names=feature_names, result=result, probability=probability)

if __name__ == "__main__":
    app.run(debug=True)
