from flask import Flask, request, jsonify  # type: ignore
from flask_cors import CORS  # type: ignore
import pandas as pd
from recommend_model import recommend_books

app = Flask(__name__)
CORS(app)

books = pd.read_csv('books.csv')

@app.route('/api/books')
def get_books():
    # Remove rows with NaN in important fields
    sample_books = books.sample(n=50)
    cleaned_books = sample_books.fillna('Unknown')  # or .dropna() if you prefer
    return jsonify(cleaned_books.to_dict(orient='records'))
 # ✅ JSON response

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    title = data['title']
    return jsonify(recommend_books(title))  # ✅ Also correct

if __name__ == '__main__':
    app.run(port=4000, debug=True)
