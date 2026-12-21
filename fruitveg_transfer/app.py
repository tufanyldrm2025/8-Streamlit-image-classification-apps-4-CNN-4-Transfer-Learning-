import streamlit as st
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import cv2


import os

@st.cache_resource
def get_model():
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fruitveg_transfer.keras')
    return load_model(model_path, compile=False)


model = get_model()


def process_image(img):
    img = np.array(img.convert("RGB"))
    img = cv2.resize(img, (128, 128))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img


st.title("Fruit and Vegetable Classification")
st.write("Upload an image of a fruit or vegetable to classify it into one of 36 classes:")
file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
file or st.stop()
img = Image.open(file)
st.image(img, caption='Uploaded Image', use_container_width=True)
image = process_image(img)
prediction = model.predict(image)
class_names = ["apple", "banana", "beetroot", "bell pepper", "cabbage", "capsicum", "carrot", "cauliflower", "chilli pepper", "corn", "cucumber", "eggplant", "garlic", "ginger", "grapes", "jalepeno", "kiwi", "lemon", "lettuce", "mango", "onion", "orange", "paprika", "pear", "peas", "pineapple", "pomegranate", "potato", "raddish", "soy beans", "spinach", "sweetcorn", "sweetpotato", "tomato", "turnip", "watermelon"]
predicted_class = np.argmax(prediction)
st.write(f"Prediction: {class_names[predicted_class]}")
st.write(f"Confidence: {prediction[0][predicted_class]:.1%}")

st.write("Top predictions:")
for i in np.argsort(prediction[0])[::-1][:3]:
    st.write(f"{class_names[i]} – {prediction[0][i]:.1%}")
    st.progress(float(prediction[0][i]))
