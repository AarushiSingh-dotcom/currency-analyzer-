from flask import Flask, render_template, request
import tensorflow as tf
from PIL import Image
import numpy as np

app = Flask(__name__)

model = tf.keras.models.load_model('model/currency_model2.h5')

labels = ['INR', 'AUD', 'EUR']  # adjust if needed

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    img = Image.open(file).convert('RGB').resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    result = labels[np.argmax(prediction)]

    return render_template('index.html', prediction=result)

if __name__ == '__main__':
   app.run(debug=True, port=5001)
