
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import sqlite3, os
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'pdf','png','jpg','jpeg','gif','doc','docx'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'laporan.db')
app.secret_key = 'change-this-secret'

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

# Initialize DB
with get_db_connection() as conn:
    conn.execute('''CREATE TABLE IF NOT EXISTS surat_masuk (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomor_berkas TEXT NOT NULL,
        tanggal_surat TEXT NOT NULL,
        nomor_surat TEXT NOT NULL,
        perihal TEXT NOT NULL,
        nomor_petunjuk TEXT,
        nomor_paket TEXT,
        file_surat TEXT
    )''')
    conn.commit()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    conn = get_db_connection()
    surat_list = conn.execute('SELECT * FROM surat_masuk ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', surat_list=surat_list, title='Laporan Surat Masuk')

@app.route('/tambah', methods=['POST'])
def tambah():
    nomor_berkas = request.form.get('nomor_berkas','').strip()
    tanggal_surat = request.form.get('tanggal_surat','').strip()
    nomor_surat = request.form.get('nomor_surat','').strip()
    perihal = request.form.get('perihal','').strip()
    nomor_petunjuk = request.form.get('nomor_petunjuk','').strip()
    nomor_paket = request.form.get('nomor_paket','').strip()

    file = request.files.get('file_surat')
    filename = None
    if file and file.filename:
        if allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            # Prevent overwrite by appending a number if exists
            base, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(save_path):
                filename = f"{base}_{counter}{ext}"
                save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                counter += 1
            file.save(save_path)
        else:
            flash('Tipe file tidak diizinkan. Gunakan PDF/JPG/PNG/DOC/DOCX.')
            return redirect(url_for('index'))

    conn = get_db_connection()
    conn.execute('''INSERT INTO surat_masuk 
        (nomor_berkas, tanggal_surat, nomor_surat, perihal, nomor_petunjuk, nomor_paket, file_surat)
        VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (nomor_berkas, tanggal_surat, nomor_surat, perihal, nomor_petunjuk, nomor_paket, filename))
    conn.commit()
    conn.close()
    flash('Data berhasil ditambahkan.')
    return redirect(url_for('index'))

@app.route('/hapus/<int:id>', methods=['POST'])
def hapus(id):
    conn = get_db_connection()
    surat = conn.execute('SELECT file_surat FROM surat_masuk WHERE id=?', (id,)).fetchone()
    if surat:
        file_surat = surat['file_surat']
        if file_surat:
            fpath = os.path.join(app.config['UPLOAD_FOLDER'], file_surat)
            if os.path.exists(fpath):
                try:
                    os.remove(fpath)
                except Exception:
                    pass
        conn.execute('DELETE FROM surat_masuk WHERE id=?', (id,))
        conn.commit()
        flash('Data berhasil dihapus.')
    conn.close()
    return redirect(url_for('index'))

@app.route('/uploads/<path:filename>')
def uploads(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=False)

# PWA helpers (service worker and manifest are served from /static)
@app.after_request
def add_header(resp):
    # Allow caching of static files for PWA
    resp.headers['Cache-Control'] = 'public, max-age=3600'
    return resp

if __name__ == '__main__':
    # host=0.0.0.0 to allow LAN access
    app.run(debug=True, host='0.0.0.0', port=5000)
