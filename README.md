```markdown
# Emotion Detector Application

## 📌 Project Overview
This project is an AI-based Emotion Detection web application developed using Python and Flask. It uses a simple emotion detection function to analyze user input text and return the emotional state.

---

## 🚀 Features

- Detects emotions from text input
- Returns structured JSON output
- Identifies dominant emotion
- Web deployment using Flask
- Error handling for invalid input
- Unit testing included
- Static code analysis with pylint (10/10 score)

---

## 🗂️ Project Structure

```

IBM\_flask/
│
├── EmotionDetection/
│   ├── **init**.py
│   └── emotion\_detection.py
│
├── test\_emotion\_detection.py
├── server.py
├── requirements.txt
└── README.md

```

---

## ⚙️ Installation

1. Clone the repository:

```

git clone <https://github.com/your-username/Emotion-Detector.git>
cd Emotion-Detector

```

2. Create virtual environment:

```

python -m venv venv

```

3. Activate environment:

```

venv\Scripts\activate

```

4. Install dependencies:

```

pip install -r requirements.txt

```

---

## ▶️ Running the Application

Run the Flask server:

```

python server.py

```

Open browser:

```

<http://127.0.0.1:5050/emotionDetector?text=I> am happy

```

---

## ✅ Running Tests

```

python test\_emotion\_detection.py

````

---

## 🧪 Example Output

```json
{
  "emotions": {
    "anger": 0.1,
    "joy": 0.7,
    "sadness": 0.1,
    "fear": 0.05,
    "disgust": 0.05
  },
  "dominant_emotion": "joy"
}
````

***

## ⚠️ Error Handling

If input is empty:

```
Invalid input
```

***

## 📊 Code Quality

Static code analysis performed using pylint:

```
Score: 10.00/10
```

***

## 👨‍💻 Author

Developed as part of IBM Data Analysis with Python Final Project.

***

## 📄 License

This project is for educational purposes.

````

---

# 🚀 ✅ GitHub Push Commands

Inside `C:\IBM_flask`:

```powershell
git init
git add .
git commit -m "Final Emotion Detector Project"

git branch -M main
git remote add origin https://github.com/your-username/Emotion-Detector.git
git push -u origin main
````

