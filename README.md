# 🎯 Face Recognition Attendance System

A production-ready automated attendance system using **InsightFace** for face recognition, **OpenCV** for real-time detection, and **Streamlit** for the web dashboard.

---

## 📸 Demo

> Real-time face recognition with name overlay and confidence score
> Streamlit dashboard with attendance reports and Excel export

---

## ✨ Features

- ✅ Real-time webcam face detection and recognition
- ✅ Image upload support for attendance marking
- ✅ 512-dimensional face embeddings via InsightFace
- ✅ Cosine similarity matching with threshold control
- ✅ SQLite database for attendance logs
- ✅ Duplicate prevention — one entry per person per day
- ✅ Age and gender detection
- ✅ Streamlit web dashboard with live stats
- ✅ Excel export for attendance reports
- ✅ Easy face registration via webcam or image

---

## 🏗️ Project Structure

```
Attendance System/
├── main.py              # Real-time webcam attendance
├── recognizer.py        # Face detection + recognition (InsightFace)
├── database.py          # SQLite database operations
├── register.py          # Register new faces
├── streamlit_app.py     # Streamlit web dashboard
├── attendance.db        # SQLite database (auto-created)
├── requirements.txt     # Dependencies
└── README.md
```

---

## 🧠 How It Works

```
Webcam / Image
      ↓
Face Detection (InsightFace MTCNN)
      ↓
Feature Extraction (512-d embedding)
      ↓
Cosine Similarity Matching
      ↓
Attendance Marked in SQLite
      ↓
Streamlit Dashboard / Excel Report
```

---

## ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| InsightFace (buffalo_l) | Face detection + 512-d embeddings |
| OpenCV | Video capture + drawing |
| SQLite | Attendance + face database |
| Streamlit | Web dashboard |
| Pandas | Data handling + Excel export |
| NumPy | Cosine similarity computation |
| Flask | REST API (optional) |

---

## 🚀 Installation

### Requirements
- Python **3.11**
- Windows 10/11 (64-bit)

### Step 1 — Clone the repository
```bash
git clone https://github.com/your-username/face-attendance-system.git
cd face-attendance-system
```

### Step 2 — Create virtual environment
```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install opencv-python numpy pandas Pillow openpyxl flask streamlit
pip install onnxruntime
pip install insightface
```

> **Note:** InsightFace will automatically download the `buffalo_l` model (~280MB) on first run.

---

## ▶️ Usage

### Register a new face

**Via webcam:**
```bash
python register.py --name "Your Name"
```
Press `s` to capture your face, `q` to quit.

**Via image:**
```bash
python register.py --name "Your Name" --image photo.jpg
```

### Run real-time attendance
```bash
python main.py
```
Press `q` to quit.

### Launch web dashboard
```bash
streamlit run streamlit_app.py
```
Open browser: http://localhost:8501

---

## 📊 Dashboard Features

| Tab | Feature |
|---|---|
| Live Detection | Upload image → detect + recognize faces |
| Register Face | Add new person via image upload |
| Attendance Report | View logs, bar chart, Excel export |

---

## 🗄️ Database Schema

**persons table**
```
id | name | embedding (512-d) | registered_at
```

**attendance table**
```
id | name | date | time | status
```

---

## 📦 Requirements

```
insightface
opencv-python
numpy
streamlit
flask
pandas
openpyxl
onnxruntime
Pillow
```

---

## ❌ Common Issues

### Model download slow
InsightFace downloads `buffalo_l.zip` (~280MB) on first run. Wait for it to complete.

### Face not detected
- Make sure face is clearly visible and well-lit
- Try a different photo with better lighting

### Module not found error
Make sure virtual environment is activated:
```bash
venv\Scripts\activate
```

---

## 🔮 Future Improvements

- [ ] Live webcam stream in Streamlit dashboard
- [ ] Multi-camera support
- [ ] Email/SMS alerts for unknown faces
- [ ] Flask REST API for mobile app integration
- [ ] Docker deployment
- [ ] Cloud database (PostgreSQL)

---

## 👤 Author

**Jawad**

- GitHub: (https://github.com/jawadsatti320)

---

## 📄 License

MIT License — free to use and modify.
