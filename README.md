# 📚 BookScope – ML-Powered Book Recommendation App

BookScope is a smart book discovery platform that combines a clean React.js frontend with a Flask-based backend. It recommends books using machine learning based on title similarity and displays trending books from a curated dataset.

---

## ✨ Features

- 🔍 ML-based book title recommendation
- 🎨 Light/Dark mode toggle for better UX
- 📈 Trending books displayed randomly on load
- ✅ Search-based recommendations using TF-IDF + Cosine Similarity
- 🔗 Fully integrated React frontend + Flask backend API

---

## 🧠 ML Logic

The recommendation engine is built using simple but powerful NLP techniques:

- **Preprocessing**: Lowercase conversion, title stripping, duplicate filtering
- **Vectorization**: TF-IDF (Term Frequency-Inverse Document Frequency) on book titles
- **Similarity Calculation**: Cosine similarity computed on the TF-IDF matrix
- **Recommendation Output**: Returns top 5 books similar to the entered title using the computed similarity score

---

## 📂 Project Structure

BookScope_Project/
│
├── frontend/ # React.js frontend
│ ├── public/
│ └── src/
│ ├── App.js # Main UI logic
│ ├── App.css # Styling
│ └── index.js
│
├── backend/ # Flask backend + ML logic
│ ├── app.py # Flask API routes
│ ├── recommend_model.py # ML logic using TF-IDF + Cosine Similarity
│ └── books.csv # Dataset (GoodBooks-10K from Kaggle)
│
└── README.md # This file

## 🚀 Run Locally

### 🔧 Prerequisites
- Python (3.8+)
- Node.js (16+)
- pip / npm

### 💻 Backend (Flask)

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate
pip install -r requirements.txt
python app.py
```
 ### 🔍Frontend (React)
```bash
Copy
Edit
cd frontend
npm install
npm start
Visit: http://localhost:3000
```

📦 Dataset
Dataset: GoodBooks-10K
Format: CSV with ~10,000 books and metadata like title, authors, image_url, etc.

🙋‍♀️ Author
Made with ❤️ by Anshika
📧 Email: anshika.sikarwar369@gmail.com

📄 License
This project is licensed under the MIT License — free to use, share, and modify.

🤝 Contributing
Contributions are welcome!
Please feel free to submit issues, PRs, or feature requests.
