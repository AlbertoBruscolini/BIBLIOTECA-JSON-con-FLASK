# ✅ Spiegazione del progetto TPSIT

---

## 📁 Struttura gerarchica dei file

TPSIT/
- `app.py` 🔧
- `books.json` 🗄️
- `README.md` 📘
- `requirements.txt` 📦
- `static/`
  - `script.js` 🟦
  - `style.css` 🎨
- `templates/`
  - `add_book.html` 📝
  - `library.html` 📚

---

## 🔍 Descrizione dei file e delle funzioni principali

### `app.py` (server Flask)
- **Scopo**: gestione delle rotte, lettura/scrittura dei dati (`books.json`) e rendering dei template.
- **Variabili principali**:
  - `DATA_FILE`: percorso di `books.json` (memoria persistente semplice).
- **Funzioni/route principali**:
  - `load_books()`
    - Carica l'elenco dei libri da `books.json`.
    - Se il file non esiste o è malformato, ritorna una lista vuota.
  - `save_books(books)`
    - Scrive la lista `books` in `books.json` con `json.dump(..., ensure_ascii=False, indent=2)`.
  - `@app.route('/')`
    - Reindirizza a `/add`.
  - `@app.route('/add', methods=['GET'])` → `add_book()`
    - Rende il template `add_book.html` (form per aggiungere libri).
  - `@app.route('/add', methods=['POST'])` → `submit_book()`
    - Riceve i dati della form tramite `request.form`.
    - Esegue validazione minima (titolo e autore obbligatori).
    - Carica `books.json`, aggiunge il nuovo libro e salva il file.
    - Reindirizza a `/library`.
  - `@app.route('/library')` → `library()`
    - Carica i libri e renderizza `library.html` passando `books` al template.

> Nota: il server gira in debug mode quando `__main__`.

### `books.json` (archivio dati)
- Contiene una lista JSON di oggetti libro con campi: `title`, `author`, `year`, `isbn`, `genre`, `description`.
- È il persistente usato dall'app; non è una vera DB ma è sufficiente per un'app semplice/educativa.

### `templates/add_book.html` (form)
- Form HTML con `id="bookForm"`, `action="/add"` e `method="post"`.
- Campi:
  - `title` (text, `required`)
  - `author` (text, `required`)
  - `year` (number)
  - `isbn` (text)
  - `genre` (text)
  - `description` (textarea)
- Include `/static/style.css` e lo script `/static/script.js`.

### `templates/library.html` (lista libri)
- Usa Jinja2 per iterare su `books` e mostrare una tabella dei libri.
- Se la lista è vuota mostra un messaggio con link per aggiungere un libro.

### `static/script.js` (validazione client)
- Al `DOMContentLoaded` aggiunge un listener alla form `#bookForm`.
- Validazioni implementate:
  - `title` richiesto
  - `author` richiesto
  - `year` (se fornito) deve essere numerico
- In caso di errori chiama `e.preventDefault()` e mostra `alert(...)` con gli errori.
- Importante: è solo validazione client; il server fa comunque controlli minimi.

---

## 🔗 Come funzionano i collegamenti tra JSON, JavaScript e le form

1. Flusso principale (sincrono, basato su form POST):
   - L'utente compila la form in `add_book.html` e preme **Aggiungi**.
   - `script.js` verifica i campi sul client; se ci sono errori blocca l'invio e mostra alert.
   - Se la validazione client passa, il browser invia una richiesta HTTP POST a `/add` (form-encoded).
   - `app.py` riceve i dati con `request.form`, esegue validazione minima, poi:
     - usa `load_books()` per leggere `books.json` (server-side)
     - aggiunge il nuovo oggetto libro alla lista
     - usa `save_books()` per riscrivere `books.json`
   - Dopo il salvataggio l'utente viene reindirizzato a `/library`, che mostra i dati attuali letti da `books.json` e iniettati nel template Jinja2.

2. Ruolo di `books.json`:
   - È il file persistente usato dal server; **non** viene mai scritto direttamente dal client.
   - Le modifiche arrivano tramite POST del server che aggiorna il file.

3. Possibilità di evoluzione (opzionale):
   - Convertire la POST tradizionale in chiamate `fetch()` per inviare/ricevere JSON via API (più moderno, permette aggiornamenti senza reload).
   - Implementare endpoint REST (es. `/api/books` GET/POST) che restituiscono/accettano JSON direttamente.

---

## 🧾 Come funzionano le form (lato client e server)

- Lato client:
  - HTML definisce `name` e `id` per ogni input; `script.js` usa `document.getElementById(...).value` per leggere i valori e validare.
  - `required` sull'HTML fornisce una validazione base, ma `script.js` aggiunge controlli extra (es. numero per `year`).
- Lato server:
  - Flask legge `request.form.get('campo')`, effettua controlli (es. `if not title or not author: return '...', 400`).
  - Se i dati sono validi, li salva in `books.json`.

> Nota di sicurezza: mancano protezioni come CSRF, escaping avanzato, validazione server-side completa e sanitizzazione. Per produzione è necessario aggiungerle.

---

## ✅ Consigli rapidi per miglioramenti

- Aggiungere CSRF (Flask-WTF) e validazione più rigorosa lato server.
- Usare endpoint JSON (`/api/books`) con `fetch()` per operazioni asincrone e aggiornamento dinamico della UI.
- Gestire errori di I/O su `books.json` con lock o usare un DB leggero (SQLite) per concorrenti/sicurezza.
- Aggiungere funzionalità CRUD (edit, delete) e paginazione per grandi raccolte.

---

Se vuoi, posso:
1. Aggiungere una sezione di esempi di request `fetch()` e di endpoint API. 💡
2. Implementare CSRF + validazione usando Flask-WTF. 🔧

Dimmi quale preferisci e la aggiungo al file o la implemento direttamente. 👨‍💻