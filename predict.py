import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

# Load model
model = tf.keras.models.load_model('model/currency_model2.h5')

# Load labels
with open('model/labels.txt', 'r') as f:
    labels = [line.strip().split(' ')[1] for line in f.readlines()]

# Input image
img_path = input("Enter image path: ")

img = image.load_img(img_path, target_size=(224,224))
img_array = (image.img_to_array(img) / 127.5) - 1
img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)

print("Currency is:", labels[np.argmax(prediction)])
