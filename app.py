from flask import Flask, render_template, request, send_file, url_for
from werkzeug.utils import secure_filename
import qrcode
from PIL import Image
import io
import os
import sqlite3
import uuid
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'pdf'}

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('database', exist_ok=True)

# Database setup
DATABASE = 'database/documents.db'

def init_db():
    """Initialize the database"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            original_filename TEXT NOT NULL,
            file_path TEXT NOT NULL,
            qr_position TEXT NOT NULL,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Home page with upload form"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and QR code generation"""
    if 'document' not in request.files:
        return 'No file uploaded', 400
    
    file = request.files['document']
    qr_position = request.form.get('qr_position', 'top-right')
    
    if file.filename == '':
        return 'No file selected', 400
    
    if file and allowed_file(file.filename):
        # Generate unique ID
        doc_id = str(uuid.uuid4())[:8]
        
        # Save original file
        filename = secure_filename(file.filename)
        file_ext = filename.rsplit('.', 1)[1].lower()
        original_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{doc_id}_original.{file_ext}")
        file.save(original_path)
        
        # Generate QR code URL
        qr_url = request.url_root + f'view/{doc_id}'
        
        # Create QR code with document overlay
        processed_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{doc_id}_qr.{file_ext}")
        add_qr_to_document(original_path, processed_path, qr_url, qr_position)
        
        # Save to database
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute(
            'INSERT INTO documents (id, original_filename, file_path, qr_position) VALUES (?, ?, ?, ?)',
            (doc_id, filename, processed_path, qr_position)
        )
        conn.commit()
        conn.close()
        
        return render_template('success.html', doc_id=doc_id, qr_url=qr_url)
    
    return 'Invalid file type', 400

def add_qr_to_document(input_path, output_path, qr_data, position='top-right'):
    """Add QR code to document image"""
    # Open the document image
    doc_image = Image.open(input_path)
    
    # Convert to RGB if necessary
    if doc_image.mode != 'RGB':
        doc_image = doc_image.convert('RGB')
    
    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_data)
    qr.make(fit=True)
    qr_image = qr.make_image(fill_color="black", back_color="white")
    
    # Resize QR code (10% of document width)
    qr_size = int(doc_image.width * 0.10)
    qr_image = qr_image.resize((qr_size, qr_size), Image.LANCZOS)
    
    # Calculate position
    margin = 20
    if position == 'top-right':
        x = doc_image.width - qr_size - margin
        y = margin
    elif position == 'top-left':
        x = margin
        y = margin
    elif position == 'bottom-right':
        x = doc_image.width - qr_size - margin
        y = doc_image.height - qr_size - margin
    else:  # bottom-left
        x = margin
        y = doc_image.height - qr_size - margin
    
    # Paste QR code onto document
    doc_image.paste(qr_image, (x, y))
    
    # Save the result
    doc_image.save(output_path, quality=95)

@app.route('/view/<doc_id>')
def view_document(doc_id):
    """View document when QR code is scanned"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT * FROM documents WHERE id = ?', (doc_id,))
    doc = c.fetchone()
    conn.close()
    
    if doc:
        return render_template('view.html', doc_id=doc_id, filename=doc[1])
    else:
        return 'Document not found', 404

@app.route('/download/<doc_id>')
def download_document(doc_id):
    """Download document with QR code"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT file_path, original_filename FROM documents WHERE id = ?', (doc_id,))
    result = c.fetchone()
    conn.close()
    
    if result:
        file_path, original_filename = result
        return send_file(file_path, as_attachment=True, download_name=f"qr_{original_filename}")
    else:
        return 'Document not found', 404

@app.route('/preview/<doc_id>')
def preview_document(doc_id):
    """Preview document image"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT file_path FROM documents WHERE id = ?', (doc_id,))
    result = c.fetchone()
    conn.close()
    
    if result:
        return send_file(result[0], mimetype='image/jpeg')
    else:
        return 'Document not found', 404

if __name__ == '__main__':
    init_db()
    # Get port from environment variable (Render provides this)
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
