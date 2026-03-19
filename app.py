from flask import Flask, render_template, request
import pickle
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    text = request.form['text']

    # Transform
    vector = vectorizer.transform([text])

    # Predict
    result = model.predict(vector)[0]

    sentiment = "Positive 😊" if result == 1 else "Negative 😞"

    # Create Graph
    labels = ['Positive', 'Negative']
    values = [1, 0] if result == 1 else [0, 1]

    plt.figure()
    plt.bar(labels, values)
    
    graph_path = "static/graph.png"
    plt.savefig(graph_path)
    plt.close()

    return render_template('index.html', prediction=sentiment, graph=graph_path)

if __name__ == "__main__":
    app.run(debug=True)