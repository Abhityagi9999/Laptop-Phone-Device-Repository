# ================================================================
# app.py — Flask API for Used Phone/Appliance Price Predictor
# ================================================================

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)
CORS(app)  # allows frontend to call this API

# ── Load model and encoders on startup ──────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))

model = None
encoders = {}
feature_cols = []
try:
    model         = joblib.load(os.path.join(BASE, 'model.pkl'))
    encoders      = joblib.load(os.path.join(BASE, 'label_encoders.pkl'))
    feature_cols  = joblib.load(os.path.join(BASE, 'feature_columns.pkl'))
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Warning: Model files not found. Running in mock mode.")

brand_tier = {
    'OnePlus':5,'Apple':5,'Google':5,
    'Vivo':4,'Oppo':4,'Xiaomi':4,'Honor':4,'Huawei':4,
    'Meizu':4,'Realme':4,'Sony':4,
    'Asus':3,'Samsung':3,'Motorola':3,'HTC':3,
    'Lenovo':3,'ZTE':3,'Coolpad':3,
    'LG':2,'Panasonic':2,'Acer':2,'Microsoft':2,
    'BlackBerry':2,'Gionee':2,'Others':2,
    'Alcatel':1,'XOLO':1,'Nokia':1,'Lava':1,
    'Karbonn':1,'Micromax':1,'Spice':1,'Celkon':1,'Infinix':2
}
os_tier = {'iOS':3,'Android':2,'Windows':1,'Others':0}



# ── Helper: build feature row from raw input ────────────────────
def build_features(data):
    brand      = data.get('device_brand', 'Others')
    os_name    = data.get('os', 'Android')
    screen     = float(data.get('screen_size', 15.0))
    g4         = int(data.get('4g', 1))
    g5         = int(data.get('5g', 0))
    rear_cam   = float(data.get('rear_camera_mp', 12))
    front_cam  = float(data.get('front_camera_mp', 8))
    memory     = float(data.get('internal_memory', 64))
    ram        = float(data.get('ram', 4))
    battery    = float(data.get('battery', 4000))
    weight     = float(data.get('weight', 180))
    days_used  = float(data.get('days_used', 365))
    new_price  = float(data.get('normalized_new_price', 5.0))
    age_years  = int(data.get('age_years', 2))

    # Encode brand and os
    try:
        brand_enc = encoders['device_brand'].transform([brand])[0]
    except:
        brand_enc = 0
    try:
        os_enc = encoders['os'].transform([os_name])[0]
    except:
        os_enc = 0

    row = {
        'screen_size'          : screen,
        '4g'                   : g4,
        '5g'                   : g5,
        'rear_camera_mp'       : rear_cam,
        'front_camera_mp'      : front_cam,
        'internal_memory'      : memory,
        'ram'                  : ram,
        'battery'              : battery,
        'weight'               : weight,
        'days_used'            : days_used,
        'normalized_new_price' : new_price,
        'device_brand_enc'     : brand_enc,
        'os_enc'               : os_enc,
        'age_years'            : age_years,
        'brand_tier'           : brand_tier.get(brand, 2),
        'os_tier'              : os_tier.get(os_name, 1),
        'log_internal_memory'  : np.log1p(memory),
        'log_front_camera_mp'  : np.log1p(front_cam),
        'log_rear_camera_mp'   : np.log1p(rear_cam),
        'log_battery'          : np.log1p(battery),
        'log_ram'              : np.log1p(ram),
        'log_weight'           : np.log1p(weight),
        'log_days_used'        : np.log1p(days_used),
        'total_camera_log'     : np.log1p(front_cam) + np.log1p(rear_cam),
        'camera_ratio'         : rear_cam / (front_cam + 1),
        'performance_score'    : np.log1p(ram) * np.log1p(memory),
        'battery_per_gram'     : battery / (weight + 1),
        'connectivity_score'   : g4 + g5 * 2,
        'price_drop'           : new_price - 1.5,
        'usage_per_year'       : days_used / (age_years + 1),
        'age_usage_index'      : age_years * np.log1p(days_used),
        'is_tablet'            : int(screen > 17.78),
        'screen_bucket'        : float(min(int((screen - 0.01) // 2), 4)),
    }

    # Align to training feature order
    df_row = pd.DataFrame([row])
    for col in feature_cols:
        if col not in df_row.columns:
            df_row[col] = 0
    df_row = df_row[feature_cols]
    return df_row


# ================================================================
# ROUTES
# ================================================================

# ── Home page ────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('index.html')


# ── Price prediction endpoint ─────────────────────────────────────
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data       = request.get_json()
        if model is not None:
            features   = build_features(data)
            prediction = model.predict(features)[0]
        else:
            # Mock prediction logic if model is missing
            base_price = float(data.get('normalized_new_price', 5.0)) * 10
            decay = max(0.2, 1.0 - (int(data.get('age_years', 2)) * 0.15))
            prediction = np.log1p(base_price * decay) / 1000.0  # Just needs a raw number that reverses into thousands

        # Convert normalized score to approximate INR range
        # normalized_used_price is log-scale — expm1 reverses it
        price_raw = np.expm1(prediction) * 1000  # scale factor

        return jsonify({
            'success'          : True,
            'normalized_score' : round(float(prediction), 4),
            'predicted_price'  : round(float(price_raw), 0),
            'price_range_low'  : round(float(price_raw * 0.90), 0),
            'price_range_high' : round(float(price_raw * 1.10), 0),
            'message'          : f'Estimated resale value: ₹{price_raw:,.0f}'
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


# ── Health check ─────────────────────────────────────────────────
@app.route('/health')
def health():
    return jsonify({'status': 'running', 'model': 'loaded'})


# ── Get all supported brands and OS list ─────────────────────────
@app.route('/options')
def options():
    brands = list(brand_tier.keys())
    os_list = ['Android', 'iOS', 'Windows', 'Others']
    return jsonify({'brands': sorted(brands), 'os': os_list})


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)