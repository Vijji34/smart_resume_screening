# Smart Resume Screening System (Flask + ML + REST API)

End-to-end project that lets you upload a resume (PDF/DOCX/TXT) or paste text,
and returns the predicted role (e.g., Data Science / Web Development) with a match score.

## ✅ Tech Stack
- Python, scikit-learn (TF-IDF + Logistic Regression in a Pipeline)
- Flask (REST API)
- HTML + CSS (simple UI)
- PDF/DOCX parsing with PyPDF2 and python-docx

---

## ▶️ Quick Start

1) **Create & activate venv**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

2) **Install dependencies**
```bash
pip install -r requirements.txt
```

3) **Train the model (uses sample data)**
```bash
python train_model.py
```
This saves the trained pipeline to `models/model.joblib`.

4) **Run the app**
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

---

## 📁 Project Structure

```text
smart_resume_screening/
├─ app.py
├─ train_model.py
├─ requirements.txt
├─ README.md
├─ models/
│  └─ model.joblib        # created after training
├─ data/
│  └─ resume_samples.csv  # tiny demo dataset
├─ app/
│  ├─ templates/
│  │  └─ index.html
│  ├─ static/
│  │  └─ style.css
│  └─ __init__.py
└─ utils/
   └─ extractors.py
```

---

## 🧪 API Usage

- `POST /api/predict`

  - **Form-Data** with either:
    - `file` (PDF/DOCX/TXT) **or**
    - `text` (raw resume text string)

  - **Response**
  ```json
  {
    "predicted_role": "Data Science",
    "match_score": 92.37
  }
  ```

---

## 📝 Notes
- The sample dataset is tiny—replace `data/resume_samples.csv` with your own rich dataset for better accuracy.
- The model is a simple baseline. Try experimenting with SVM, LinearSVC (with CalibratedClassifierCV), or better feature engineering.
