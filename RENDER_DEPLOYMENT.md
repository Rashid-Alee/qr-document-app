# 🚀 Deploy to Render.com - Step by Step Guide

## Prerequisites
- GitHub account (free)
- Render.com account (free)
- Your QR Document App files

---

## Part 1: Upload Your Code to GitHub

### Step 1: Create GitHub Account
1. Go to: **https://github.com**
2. Sign up (it's FREE)
3. Verify your email

### Step 2: Create New Repository
1. Click the **"+"** button (top right) → **"New repository"**
2. Repository name: `qr-document-app`
3. Description: `QR Code Document Generator`
4. Select **"Public"**
5. ✅ Check **"Add a README file"**
6. Click **"Create repository"**

### Step 3: Upload Your Files
1. In your new repository, click **"uploading an existing file"** or **"Add file"** → **"Upload files"**
2. Drag and drop ALL these files from your computer:
   ```
   - app.py
   - requirements.txt
   - build.sh
   - templates/ folder (with all HTML files inside)
   - README.md
   - QUICK_START.md
   ```
3. Click **"Commit changes"**

**✅ Your code is now on GitHub!**

---

## Part 2: Deploy to Render

### Step 1: Create Render Account
1. Go to: **https://render.com**
2. Click **"Get Started"**
3. Sign up with **GitHub** (easiest way - click "Sign up with GitHub")
4. Authorize Render to access your GitHub

### Step 2: Create New Web Service
1. On Render Dashboard, click **"New +"** → **"Web Service"**
2. You'll see your GitHub repositories
3. Find **`qr-document-app`** and click **"Connect"**

### Step 3: Configure Your Service

Fill in these settings:

**Name:** `qr-document-app` (or any name you like)

**Region:** Choose closest to you (e.g., `Oregon (US West)`)

**Branch:** `main` (should be auto-selected)

**Root Directory:** Leave blank

**Runtime:** `Python 3`

**Build Command:**
```
chmod +x build.sh && ./build.sh
```

**Start Command:**
```
gunicorn app:app
```

**Instance Type:** `Free` ✅

### Step 4: Environment Variables (Optional)
Click **"Advanced"** → **"Add Environment Variable"**

Add this if you want:
```
KEY: PYTHON_VERSION
VALUE: 3.11.0
```

### Step 5: Deploy!
1. Click **"Create Web Service"**
2. Wait 3-5 minutes for deployment
3. You'll see build logs

---

## Part 3: Test Your Live App! 🎉

### When Deployment is Complete:

1. You'll see: **"Your service is live 🎉"**
2. Your app URL will be something like:
   ```
   https://qr-document-app.onrender.com
   ```
3. Click the URL to open your app!

### Upload a Document:
1. Go to your live URL
2. Upload a test document
3. Generate QR code
4. **The QR code will now have your LIVE URL!** 🚀
5. Download the document and test scanning the QR code on your phone

---

## ⚠️ Important Notes

### Free Tier Limitations:
- App "sleeps" after 15 minutes of inactivity
- Takes ~30-50 seconds to wake up when someone visits
- This is NORMAL for free tier

### File Storage Warning:
⚠️ **Render's free tier has ephemeral storage** - uploaded files may be deleted when the app restarts/sleeps.

**Solutions:**
1. **For testing:** This is fine
2. **For production:** 
   - Upgrade to paid plan ($7/month for persistent disk)
   - OR use cloud storage (AWS S3, Cloudinary, etc.)

### Updating Your App:
When you make changes:
1. Upload updated files to GitHub
2. Render will automatically rebuild and deploy! ✅

---

## Troubleshooting

### Build Failed?
Check the logs. Common issues:
- Missing files in GitHub
- Typo in commands
- `build.sh` needs execute permissions (we added `chmod +x`)

### App Won't Start?
- Make sure `gunicorn` is in requirements.txt ✅
- Check start command is: `gunicorn app:app`

### Can't Access App?
- Wait for deployment to complete (check logs)
- Try refreshing after 1-2 minutes
- Check if Render shows "Live" status

---

## Your App is LIVE! 🎉

**Share your URL:** `https://your-app-name.onrender.com`

Anyone in the world can:
1. Visit your URL
2. Upload documents
3. Generate QR codes
4. Scan QR codes and view documents on mobile!

---

## Next Steps

### Want Custom Domain?
1. Buy domain from Namecheap/GoDaddy
2. In Render: Settings → Custom Domain → Add your domain
3. Follow DNS instructions

### Want Better Performance?
Upgrade to paid plan:
- No sleep time
- Persistent storage
- More RAM/CPU
- From $7/month

---

## Quick Reference Commands

**If you make changes locally and want to update:**

```bash
# In your project folder
git add .
git commit -m "Updated app"
git push
```

Render will automatically redeploy!

---

Need help? Check Render's docs: https://render.com/docs
