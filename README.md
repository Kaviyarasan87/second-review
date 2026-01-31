# 🔧 PredMaint AI - Standalone UI Demo

**Deployment-Ready UI Demo Version**

> Lightweight, standalone demonstration of PredMaint AI interface with **zero dependencies** except Streamlit.

---

## 🎯 Purpose

This is a **fully independent** UI demonstration build designed for:

- ✅ **Separate deployment** with its own URL
- ✅ **Review presentations** without backend complexity
- ✅ **Quick demonstrations** without ML setup
- ✅ **Minimal resource** requirements

**No ML models | No data processing | No external dependencies**

---

## 🚀 Quick Start

### Run Locally

```bash
cd predmaint_ui_demo
streamlit run app.py
```

Application opens at `http://localhost:8501`

### Deploy to Streamlit Cloud

1. Push this folder to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy from `app.py`
4. Done! Get your unique URL

### Deploy to Render

1. Connect your Git repository
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `streamlit run app.py --server.port=$PORT`
4. Deploy!

---

## 📁 Project Structure

```
predmaint_ui_demo/
├── app.py                      # Entry point
├── requirements.txt            # Dependencies (Streamlit only)
├── pages/                      # Application pages
│   ├── 1_Home.py              # Landing page
│   ├── 2_Manual_Input.py      # Manual input form
│   ├── 3_Batch_Input.py       # CSV upload interface
│   └── 4_Realtime_Simulator.py # Animated simulator
└── static/
    └── style.css              # Professional styling
```

**Total Files:** 7  
**Total Size:** ~50 KB  
**Dependencies:** 1 (Streamlit)

---

## 📄 Pages Overview

### 🏠 Home Page

**Features:**

- Professional gradient header
- 3 clickable feature cards
- System capabilities metrics
- Key features overview
- Responsive design

**Navigation:** Central hub for all features

---

### 📊 Manual Input Page

**Features:**

- 5 interactive parameter sliders:
  - Air Temperature
  - Process Temperature
  - Rotational Speed
  - Torque
  - Tool Wear
- Predict button with demo results
- Status badges (NORMAL/WARNING/CRITICAL)
- Detailed metrics display

**Demo Logic:** Simple risk scoring based on slider values

---

### 📁 Batch Processing Page

**Features:**

- CSV file upload interface
- Process button
- System overview metrics (demo data)
- HTML table with sample results
- CSV format documentation

**Demo Results:** Fixed sample data (no actual processing)

---

### ⚙️ Realtime Simulator Page

**Features:**

- Animated rotating motor icon
- Variable animation speed (based on RPM)
- RPM and Load sliders
- Safety toggles (Buzzer, Auto Shutdown)
- Live metrics dashboard
- Sensor readings table
- Alert system

**Animation:** Pure CSS with dynamic speed classes

---

## 🎨 Design Features

### Visual Elements

- ✅ Modern gradient backgrounds
- ✅ Professional status badges
- ✅ Hover animations on cards
- ✅ CSS-based motor rotation
- ✅ Color-coded alerts
- ✅ Responsive layout

### Color Scheme

| Element   | Color       | Hex Code  |
| --------- | ----------- | --------- |
| Primary   | Purple-Blue | `#667eea` |
| Secondary | Purple      | `#764ba2` |
| Success   | Green       | `#10b981` |
| Warning   | Orange      | `#f59e0b` |
| Critical  | Red         | `#ef4444` |

---

## 🛠️ Technical Details

### Dependencies

**ONLY ONE:**

```txt
streamlit>=1.28.0
```

**That's it!** No pandas, no scikit-learn, no joblib, no plotly.

### Why Minimal Dependencies?

- ✅ Faster deployment
- ✅ Smaller image size
- ✅ Fewer security vulnerabilities
- ✅ Easier maintenance
- ✅ Lower hosting costs

### Browser Compatibility

- ✅ Chrome (Recommended)
- ✅ Firefox
- ✅ Edge
- ✅ Safari
- ✅ Mobile browsers

---

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Free & Easiest)

**Steps:**

1. Create GitHub repository
2. Push `predmaint_ui_demo/` folder
3. Go to [share.streamlit.io](https://share.streamlit.io)
4. Click "New app"
5. Select repository and `app.py`
6. Deploy!

**Result:** Free HTTPS URL like `your-app.streamlit.app`

---

### Option 2: Render (Free Tier Available)

**Steps:**

1. Create `render.yaml` (optional):

```yaml
services:
  - type: web
    name: predmaint-ui-demo
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Connect Git repository
3. Render auto-detects and deploys

**Result:** Free HTTPS URL like `your-app.onrender.com`

---

### Option 3: Heroku

**Steps:**

1. Create `Procfile`:

```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy via Heroku CLI or GitHub integration

---

### Option 4: Docker

**Dockerfile:**

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## ⚙️ Configuration

### Environment Variables

**None required!** This app has zero configuration needs.

### Port Configuration

Default: `8501`

To change:

```bash
streamlit run app.py --server.port=8080
```

For cloud deployment (Render, Heroku):

```bash
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

---

## ✅ What This Demo DOES

- ✅ Display professional UI screens
- ✅ Show input forms and controls
- ✅ Demonstrate navigation flow
- ✅ Preview result layouts
- ✅ Animate motor simulation
- ✅ Responsive design
- ✅ Works on all devices

---

## ❌ What This Demo DOES NOT Do

- ❌ Run ML predictions
- ❌ Process CSV files
- ❌ Save data
- ❌ Send emails
- ❌ Connect to databases
- ❌ Require user accounts

**This is intentional** - it's a pure UI demonstration!

---

## 🔍 Testing Checklist

Before deployment, verify:

- [ ] App starts without errors
- [ ] Home page loads
- [ ] All navigation buttons work
- [ ] Manual Input sliders respond
- [ ] Batch Upload interface shows
- [ ] Motor animation rotates
- [ ] All pages display correctly
- [ ] No console errors
- [ ] CSS loads properly
- [ ] Mobile view works

---

## 📊 Resource Requirements

### Local Development

- **RAM:** 50-100 MB
- **CPU:** Minimal
- **Storage:** < 1 MB

### Deployment (Streamlit Cloud Free Tier)

- **RAM:** 1 GB (plenty of headroom)
- **CPU:** Shared
- **Bandwidth:** Unlimited
- **Build Time:** < 30 seconds

---

## 🆚 Comparison with Main Project

| Feature      | Main Project  | Standalone Demo |
| ------------ | ------------- | --------------- |
| Dependencies | 8+ packages   | 1 package       |
| Size         | ~100 MB+      | < 1 MB          |
| ML Models    | ✅ Required   | ❌ None         |
| Database     | ✅ Connected  | ❌ None         |
| Email Alerts | ✅ Functional | ❌ UI Only      |
| Pages        | 5-6 pages     | 4 pages         |
| Deployment   | Complex       | Simple          |
| Cost to Host | Higher        | Minimal/Free    |

---

## 🎓 Use Cases

### Perfect For:

1. **Presentations** - Show UI without backend complexity
2. **Client Demos** - Quick visual demonstration
3. **Portfolio** - Showcase UI design skills
4. **Prototyping** - Test interface concepts
5. **Reviews** - Get feedback on design
6. **Light Testing** - UI/UX validation

### NOT Suitable For:

- Production predictions
- Actual motor monitoring
- Data analysis tasks
- Mission-critical operations

---

## 🔄 Updating the Demo

### To modify a page:

1. Edit file in `pages/` directory
2. Save changes
3. Streamlit auto-reloads
4. Test in browser

### To change styling:

1. Edit `static/style.css`
2. Refresh browser
3. Changes apply immediately

### No build process needed!

---

## 📝 Deployment Checklist

### Pre-Deployment

- [x] All files present
- [x] requirements.txt minimal
- [x] No hardcoded paths
- [x] No sensitive data
- [x] CSS file accessible
- [x] All pages work
- [x] Demo notes visible

### Post-Deployment

- [ ] Test deployed URL
- [ ] Verify all pages load
- [ ] Check mobile view
- [ ] Test navigation
- [ ] Monitor performance

---

## 🎯 Performance Tips

### For Faster Loading:

1. Keep CSS minimal ✅
2. Avoid large images ✅
3. Use system fonts ✅
4. Minimize HTML ✅
5. Cache CSS loading ✅

**Already optimized!**

---

## 🐛 Troubleshooting

### App won't start?

```bash
# Check Streamlit version
streamlit --version

# Upgrade if needed
pip install --upgrade streamlit
```

### CSS not loading?

- Verify `static/style.css` exists
- Check file path in page imports
- Try hard refresh (Ctrl+Shift+R)

### Pages not found?

- Ensure `pages/` folder exists
- Check file naming: `1_Home.py`, `2_Manual_Input.py`, etc.

---

## 📞 Support

### Questions?

- Check Streamlit docs: [docs.streamlit.io](https://docs.streamlit.io)
- Streamlit forum: [discuss.streamlit.io](https://discuss.streamlit.io)

---

## 📄 License

Same as main project - MIT License

---

## 🎉 Ready to Deploy!

This standalone demo is **production-ready** and can be deployed immediately to:

- ✅ Streamlit Cloud
- ✅ Render
- ✅ Heroku
- ✅ Docker
- ✅ Any Python hosting

**No additional configuration required!**

---

Built with ❤️ using Streamlit | UI Demo Version

Last Updated: January 2026
