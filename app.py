from flask import Flask, request, jsonify
import pandas as pd
from sentiment_model import analyze_sentiment

app = Flask(__name__)

@app.route('/')
def home():
    return "Sentiment Analysis API is running."

@app.route('/analyze', methods=['POST'])
def analyze():
    print("Incoming request...")

    if 'file' not in request.files:
        print("No file part in request!")
        return jsonify({"error": "No file uploaded with key 'file'"}), 400

    file = request.files['file']
    print(f"Received file: {file.filename}")

    try:
        df = pd.read_csv(file)
    except Exception as e:
        print("CSV read error:", e)
        return jsonify({"error": f"Failed to read CSV: {str(e)}"}), 500

    if 'Text' not in df.columns:
        print("Missing 'Text' column")
        return jsonify({"error": "Missing 'Text' column in CSV"}), 400

    df['Predicted_Sentiment'] = df['Text'].apply(analyze_sentiment)

    return jsonify(df[['Text', 'Predicted_Sentiment']].to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True)
