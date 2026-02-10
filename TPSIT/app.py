from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'books.json')


def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_books(books):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    return redirect(url_for('add_book'))


@app.route('/add', methods=['GET'])
def add_book():
    return render_template('add_book.html')


@app.route('/add', methods=['POST'])
def submit_book():
    # raccogli dati dalla form
    book = {
        'title': request.form.get('title', '').strip(),
        'author': request.form.get('author', '').strip(),
        'year': request.form.get('year', '').strip(),
        'isbn': request.form.get('isbn', '').strip(),
        'genre': request.form.get('genre', '').strip(),
        'description': request.form.get('description', '').strip()
    }

    # validazione minimale lato server
    if not book['title'] or not book['author']:
        return 'Titolo e autore richiesti', 400

    books = load_books()
    books.append(book)
    save_books(books)

    return redirect(url_for('library'))


@app.route('/library')
def library():
    books = load_books()
    return render_template('library.html', books=books)


if __name__ == '__main__':
    app.run(debug=True)
