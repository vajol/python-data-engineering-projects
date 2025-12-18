from flask import Flask, request, jsonify
from flask_httpauth import HTTPBasicAuth
from functools import wraps
import pandas as pd
from datetime import datetime
import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
auth = HTTPBasicAuth()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple in-memory storage
data_store = {}
cache = {}

users = {
    "admin": "password123"
}

@auth.verify_password
def verify_password(username, password):
    if username in users and users[username] == password:
        return username

def cache_result(expire_seconds=300):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            key = request.path
            if key in cache and (datetime.now() - cache[key]['time']).seconds < expire_seconds:
                return cache[key]['result']
            result = f(*args, **kwargs)
            cache[key] = {'result': result, 'time': datetime.now()}
            return result
        return wrapper
    return decorator

@app.route('/ingest', methods=['POST'])
@auth.login_required
def ingest_data():
    try:
        data = request.json
        if not data or 'dataset' not in data or 'records' not in data:
            return jsonify({"error": "Invalid data format"}), 400
        
        df = pd.DataFrame(data['records'])
        
        # Perform some data cleaning and transformation
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['value'] = pd.to_numeric(df['value'], errors='coerce')
        df = df.dropna()
        
        # Convert timestamp to string before storing
        df['timestamp'] = df['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
        
        # Store processed data
        data_store[data['dataset']] = df.to_dict(orient='records')
        
        logger.info(f"Ingested {len(df)} records for dataset {data['dataset']}")
        logger.debug(f"Current data_store keys: {list(data_store.keys())}")
        return jsonify({"message": f"Successfully ingested {len(df)} records"}), 201
    except Exception as e:
        logger.error(f"Error in data ingestion: {str(e)}")
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500

@app.route('/data/<dataset>', methods=['GET'])
@auth.login_required
@cache_result(expire_seconds=60)
def get_data(dataset):
    logger.debug(f"Attempting to retrieve dataset: {dataset}")
    logger.debug(f"Current data_store keys: {list(data_store.keys())}")
    
    if dataset not in data_store:
        logger.warning(f"Dataset '{dataset}' not found in data_store")
        return jsonify({"error": f"Dataset '{dataset}' not found"}), 404
    
    try:
        # Perform some aggregation
        df = pd.DataFrame(data_store[dataset])
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['date'] = df['timestamp'].dt.strftime('%Y-%m-%d')  # Convert to string
        result = df.groupby('date')['value'].agg(['mean', 'max', 'min']).to_dict(orient='index')
        
        # Convert numpy types to Python native types for JSON serialization
        for date, values in result.items():
            result[date] = {k: v.item() if hasattr(v, 'item') else v for k, v in values.items()}
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error in data retrieval: {str(e)}")
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)