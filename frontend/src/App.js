import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [books, setBooks] = useState([]);
  const [theme, setTheme] = useState('light');
  const [query, setQuery] = useState('');
  const [recommendations, setRecommendations] = useState([]);

useEffect(() => {
  axios.get('http://localhost:4000/api/books')
    .then(res => {
      console.log("📚 Final book array:", res.data);
      console.log("🔎 Type of res.data:", typeof res.data);
      console.log("🔍 First book:", Array.isArray(res.data) ? res.data[0] : 'Not an array');
      console.log("📦 Is array:", Array.isArray(res.data));
      setBooks(res.data); // Directly assign, no parse
    })
    .catch(err => {
      console.error("❌ Error fetching books:", err);
    });
}, []);


  const toggleTheme = () => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  };

 const handleRecommend = () => {
  if (!query) return;
  axios.post('http://localhost:4000/api/recommend', { title: query })
    .then(res => {
      console.log("📘 Recommendations:", res.data);
      setRecommendations(res.data);
    })
    .catch(err => {
      console.error("❌ Recommendation Error:", err);
    });
};

  return (
    <div className={`App ${theme}`}>
      <header>
        <h1>📚 BookScope</h1>
        <button onClick={toggleTheme}>
          Toggle {theme === 'light' ? 'Dark' : 'Light'} Mode
        </button>
      </header>

      <section className="search">
        <input
          type="text"
          value={query}
          placeholder="Enter book title..."
          onChange={e => setQuery(e.target.value)}
        />
        <button onClick={handleRecommend}>Get Recommendations</button>
      </section>

      <h2>🔥 Trending Books</h2>
<div className="book-grid">
  {Array.isArray(books) && books.length > 0 ? (
    books.map((book, idx) => {
      console.log("🎯 Rendering trending book:", book.title);
      return (
        <div className="book-card" key={idx}>
          <img src={book.image_url} alt={book.title} />
          <h3>{book.title}</h3>
          <p>{book.authors}</p>
        </div>
      );
    })
  ) : (
    <p>📭 No trending books available.</p>
  )}
</div>

      {recommendations.length > 0 && (
        <>
          <h2>🔍 Recommendations</h2>
          <div className="book-grid">
            {recommendations.map((book, idx) => (
              <div className="book-card" key={idx}>
                <img src={book.image_url} alt={book.title} />
                <h3>{book.title}</h3>
                <p>{book.authors}</p>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}

export default App;
