# ✅ DEPLOYMENT CHECKLIST

## Quick Setup (5-10 minutes)

### □ Step 1: GitHub
- [ ] Create GitHub account at https://github.com
- [ ] Create new repository named `qr-document-app`
- [ ] Upload these files:
  - [ ] app.py
  - [ ] requirements.txt
  - [ ] build.sh
  - [ ] templates folder (all HTML files)
  - [ ] .gitignore

### □ Step 2: Render
- [ ] Create Render account at https://render.com
- [ ] Sign in with GitHub
- [ ] Click "New +" → "Web Service"
- [ ] Connect to `qr-document-app` repository

### □ Step 3: Configure
- [ ] Name: `qr-document-app` (or your choice)
- [ ] Runtime: `Python 3`
- [ ] Build Command: `chmod +x build.sh && ./build.sh`
- [ ] Start Command: `gunicorn app:app`
- [ ] Instance Type: **Free**
- [ ] Click "Create Web Service"

### □ Step 4: Wait & Test
- [ ] Wait 3-5 minutes for deployment
- [ ] Open your live URL: `https://yourapp.onrender.com`
- [ ] Upload a test document
- [ ] Download and scan QR code on phone
- [ ] ✅ Success!

---

## Your Live URL
After deployment, your URL will be:
```
https://qr-document-app-XXXX.onrender.com
```

Copy this and share with friends! 🚀

---

## Important Notes
- ⏰ Free apps sleep after 15 min (wake up in ~30 seconds)
- 💾 Files persist but may be cleared on redeploy
- 🔄 GitHub updates auto-deploy to Render
- 💰 Upgrade to paid ($7/mo) for always-on + persistent storage

---

## Need Help?
📖 See full guide: `RENDER_DEPLOYMENT.md`
