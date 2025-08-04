import pandas as pd

def clean_books(input_file='books_raw.csv', output_file='books.csv'):
    # Load raw dataset
    books = pd.read_csv(input_file)

    # Drop rows missing essential data
    books = books.dropna(subset=['title', 'authors', 'average_rating'])

    # Fill missing values for other fields
    fill_defaults = {
        'original_title': '',
        'language_code': '',
        'original_publication_year': 0,
        'ratings_count': 0,
        'work_ratings_count': 0,
        'work_text_reviews_count': 0,
        'ratings_1': 0,
        'ratings_2': 0,
        'ratings_3': 0,
        'ratings_4': 0,
        'ratings_5': 0,
        'image_url': '',
        'small_image_url': ''
    }

    books.fillna(value=fill_defaults, inplace=True)

    # Remove duplicate titles
    books = books.drop_duplicates(subset='title')

    # Final selection of columns
    selected_columns = [
        'id', 'book_id', 'best_book_id', 'work_id', 'books_count', 'isbn', 'isbn13',
        'authors', 'original_publication_year', 'original_title', 'title',
        'language_code', 'average_rating', 'ratings_count', 'work_ratings_count',
        'work_text_reviews_count', 'ratings_1', 'ratings_2', 'ratings_3',
        'ratings_4', 'ratings_5', 'image_url', 'small_image_url'
    ]

    # Keep only relevant columns
    books = books[selected_columns]

    # Save cleaned dataset
    books.to_csv(output_file, index=False)
    print(f"✅ Cleaned dataset saved to {output_file} with {len(books)} entries.")

if __name__ == "__main__":
    clean_books()
