# Sentiment Analysis Web App

A simple web application built with **Flask** that predicts whether a given text is **positive** or **negative** using a trained machine learning model.

---

## 🚀 Features

* Predict sentiment from user input text
* Displays result as:

  * Positive 😊
  * Negative 😞
* Generates a bar graph visualization of prediction
* Simple and user-friendly interface

---

## 🛠️ Tech Stack

* Python
* Flask
* Scikit-learn
* Matplotlib
* Pickle (for model storage)

---

## 📁 Project Structure

```
├── app.py
├── model.pkl
├── vectorizer.pkl
├── templates/
│   └── index.html
├── static/
│   └── graph.png
```

---

## ⚙️ Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/your-username/sentiment-analysis-app.git
cd sentiment-analysis-app
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install flask scikit-learn matplotlib
```

4. Make sure these files are present:

* `model.pkl`
* `vectorizer.pkl`

---

## ▶️ Running the App

```bash
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000/
```

---

## 🧠 How It Works

1. User inputs text
2. Text is transformed
