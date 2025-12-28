# 🚀 QUICK START GUIDE

## Get Started in 3 Minutes!

### Step 1: Open Terminal/Command Prompt
- **Windows**: Press `Win + R`, type `cmd`, press Enter
- **Mac**: Press `Cmd + Space`, type `terminal`, press Enter
- **Linux**: Press `Ctrl + Alt + T`

### Step 2: Navigate to Project Folder
```bash
cd path/to/qr_document_app
```

Example on Windows:
```bash
cd C:\Users\YourName\Downloads\qr_document_app
```

Example on Mac/Linux:
```bash
cd ~/Downloads/qr_document_app
```

### Step 3: Create Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear at the start of your command line.

### Step 4: Install Required Packages
```bash
pip install -r requirements.txt
```

Wait for installation to complete (about 1-2 minutes).

### Step 5: Run the App
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Running on http://YOUR_IP:5000
```

### Step 6: Open in Browser
Open your web browser and go to:
```
http://localhost:5000
```

## 🎉 That's It! You're Ready!

### Quick Test:
1. Upload any image (JPG, PNG)
2. Select QR position (default: top-right)
3. Click "Generate QR Code"
4. Download the document with QR code
5. Scan the QR code with your phone

## 📱 Access from Your Phone

1. Make sure your phone and computer are on the same WiFi network
2. Find your computer's IP address:
   - **Windows**: Run `ipconfig` in Command Prompt
   - **Mac/Linux**: Run `ifconfig` in Terminal
3. On your phone's browser, go to: `http://YOUR_IP:5000`

Example: `http://192.168.1.100:5000`

## ⚠️ Common Issues

**"Python not found"**
- Make sure Python is installed: Download from python.org
- Try using `python3` instead of `python`

**"pip not found"**
- Use: `python -m pip install -r requirements.txt`

**Port 5000 already in use**
- Edit `app.py`, change last line to: `app.run(debug=True, port=8080)`
- Access at: `http://localhost:8080`

**Can't access from phone**
- Check firewall settings
- Make sure both devices are on same network
- Try turning off VPN

## 🛑 To Stop the App
Press `Ctrl + C` in the terminal

## Need Help?
Check the full `README.md` file for detailed instructions!
