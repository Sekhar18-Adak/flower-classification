import os
import keras
from keras.models import load_model
import streamlit as st 
import tensorflow as tf
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="🌸 Flower Classification",
    page_icon="🌸",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
        .main {
            padding-top: 2rem;
        }
        .stFileUploader {
            max-width: 500px;
            margin: 0 auto;
        }
        .prediction-result {
            padding: 20px;
            border-radius: 10px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-align: center;
            font-size: 20px;
            margin-top: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        .confidence-score {
            font-size: 28px;
            font-weight: bold;
            margin-top: 10px;
        }
        .flower-name {
            font-size: 24px;
            margin-top: 5px;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1>🌸 Flower Classification</h1>
        <p style="font-size: 18px; color: #666;">Identify any flower with our AI-powered model</p>
    </div>
""", unsafe_allow_html=True)

flower_names = ['Lilly', 'Lotus', 'Orchid', 'Sunflower', 'Tulip']

model = load_model('Flower_Recog_Model.h5')

def classify_images(image_path):
    input_image = tf.keras.utils.load_img(image_path, target_size=(180,180))
    input_image_array = tf.keras.utils.img_to_array(input_image)
    input_image_exp_dim = tf.expand_dims(input_image_array,0)

    predictions = model.predict(input_image_exp_dim)
    result = tf.nn.softmax(predictions[0])
    outcome = 'The Image belongs to ' + flower_names[np.argmax(result)] + ' with a score of '+ str(np.max(result)*100)
    return outcome, flower_names[np.argmax(result)], np.max(result)*100

# File uploader
st.markdown("<div style='text-align: center; margin-bottom: 20px;'><p style='font-size: 16px; color: #555;'>Upload a flower image for classification</p></div>", unsafe_allow_html=True)

uploaded_file = st.file_uploader('Upload an Image', type=['jpg', 'jpeg', 'png', 'gif'], label_visibility="collapsed")

if uploaded_file is not None:
    # Save uploaded file
    with open(os.path.join('upload', uploaded_file.name), 'wb') as f:
        f.write(uploaded_file.getbuffer())
    
    # Display uploaded image
    st.markdown("<div style='text-align: center; margin-top: 20px;'><p style='font-size: 14px; color: #888;'>Uploaded Image:</p></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(uploaded_file, width=300)
    
    # Classify and display results
    with st.spinner('🔍 Analyzing flower...'):
        outcome, flower_class, confidence = classify_images(os.path.join('upload', uploaded_file.name))
        
        # Display result in an attractive way
        st.markdown(f"""
            <div class="prediction-result">
                <div style="font-size: 16px; opacity: 0.9;">This flower is a</div>
                <div class="flower-name">🌼 {flower_class}</div>
                <div class="confidence-score">{confidence:.2f}%</div>
                <div style="font-size: 14px; margin-top: 10px; opacity: 0.9;">Confidence Score</div>
            </div>
        """, unsafe_allow_html=True)
        
        # Additional info
        st.markdown(f"""
            <div style="text-align: center; margin-top: 20px; padding: 15px; background-color: #f0f2f6; border-radius: 10px;">
                <p style="margin: 0; color: #555;"><strong>Full Result:</strong></p>
                <p style="margin: 10px 0; color: #333;">{outcome}</p>
            </div>
        """, unsafe_allow_html=True)

