# QR Document Generator

A simple web application that adds QR codes to documents. When scanned, the QR code opens the document on any mobile device.

## Features

✅ Upload document images (JPG, PNG, PDF)
✅ Choose QR code position (4 corners)
✅ Generate unique QR code for each document
✅ Permanent storage in database
✅ Mobile-friendly document viewer
✅ Download documents with QR codes
✅ Share document links

## Requirements

- Python 3.8 or higher
- pip (Python package installer)

## Installation & Setup

### Step 1: Navigate to Project Folder

```bash
cd qr_document_app
```

### Step 2: Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The app will start on: **http://localhost:5000**

## How to Use

### 1. Upload Document
- Open your browser and go to `http://localhost:5000`
- Click to select your document image
- Choose QR code position (top-right, top-left, bottom-right, bottom-left)
- Click "Generate QR Code"

### 2. Download Document
- After upload, you'll see a success page
- Click "Download Document with QR" to get your document with QR code
- Print this document!

### 3. Scan QR Code
- Use any QR code scanner on your phone
- Scan the QR code on the printed document
- The document will open on your mobile browser
- You can download or share it

## Project Structure

```
qr_document_app/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
│
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Upload page
│   ├── success.html      # Success page
│   └── view.html         # Document viewer
│
├── uploads/              # Uploaded documents (created automatically)
└── database/             # SQLite database (created automatically)
    └── documents.db
```

## Database Schema

**documents table:**
- `id` - Unique document ID (8 characters)
- `original_filename` - Original file name
- `file_path` - Path to stored file
- `qr_position` - QR code position
- `upload_date` - Upload timestamp

## Configuration

You can modify these settings in `app.py`:

```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Max file size (16MB)
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'pdf'}
```

## Troubleshooting

**Issue: Port 5000 already in use**
```bash
# Change port in app.py, last line:
app.run(debug=True, host='0.0.0.0', port=8080)  # Use 8080 instead
```

**Issue: Module not found**
```bash
pip install -r requirements.txt --upgrade
```

**Issue: Permission denied on uploads folder**
```bash
# On Mac/Linux, give permissions:
chmod 755 uploads/
```

## Making it Accessible from Your Phone (Same Network)

1. Find your computer's local IP address:
   - **Windows**: Open CMD and type `ipconfig`, look for IPv4 Address
   - **Mac/Linux**: Open Terminal and type `ifconfig` or `ip addr`

2. Run the app:
   ```bash
   python app.py
   ```

3. On your phone, open browser and go to:
   ```
   http://YOUR_COMPUTER_IP:5000
   ```
   Example: `http://192.168.1.100:5000`

## Deployment (Optional)

To deploy to a production server, consider:
- Use **Gunicorn** instead of Flask development server
- Use **PostgreSQL** instead of SQLite
- Deploy on **Heroku**, **DigitalOcean**, or **AWS**
- Add HTTPS with SSL certificate

## License

Free to use and modify!

## Support

If you encounter any issues, check:
1. Python version (3.8+)
2. All dependencies installed
3. Proper file permissions
4. Firewall settings (if accessing from phone)
