# 🌸 Flower Classification Model

A deep learning-based flower classification system built with Convolutional Neural Networks (CNN) and TensorFlow. This model identifies and classifies 5 different types of flowers using a beautiful Streamlit web interface.

## 📋 Features

- **AI-Powered Classification**: Accurately identifies 5 types of flowers
- **Beautiful Web Interface**: User-friendly Streamlit UI with attractive design
- **Quick Results**: Real-time flower classification with confidence scores
- **Easy to Use**: Simple one-button upload interface
- **Pre-trained Model**: Ready-to-use trained model included

## 🌼 Supported Flower Types

The model can classify the following flowers:
1. **Lilly** 🌷
2. **Lotus** 🪷
3. **Orchid** 🌸
4. **Sunflower** 🌻
5. **Tulip** 🌹

## 📦 Libraries & Dependencies

```
- TensorFlow/Keras (2.x) - Deep Learning framework
- Streamlit - Web application framework
- NumPy - Numerical computing
- PIL/Pillow - Image processing
- OpenCV (optional) - Image manipulation
```

## 🚀 Installation Guide

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd your_project_directory
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv CNN
CNN\Scripts\activate

# macOS/Linux
python -m venv CNN
source CNN/bin/activate
```

### Step 3: Install Required Libraries
```bash
pip install -r requirements.txt
```

**Or install manually:**
```bash
pip install streamlit
pip install tensorflow
pip install keras
pip install numpy
pip install pillow
```

### Step 4: Prepare the Project
```bash
# Make sure you have the following files in your project directory:
# - app.py (Streamlit application)
# - Flower_Recog_Model.h5 (Pre-trained model)
# - flower_images/ (Training data folder - optional)
# - upload/ (Upload folder for processed images)

# Create upload folder if it doesn't exist
mkdir upload
```

## 💻 Usage

### Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### How to Use

1. **Upload an Image**
   - Click on the file uploader
   - Select a flower image (JPG, JPEG, PNG, or GIF)
   - The image will be uploaded and processed

2. **View Results**
   - The uploaded image will be displayed
   - Model will analyze the image
   - Results show:
     - Flower name/classification
     - Confidence score (0-100%)
     - Full prediction details

## 📁 Project Structure

```
cnn/
├── app.py                          # Streamlit web application
├── model.ipynb                     # Jupyter notebook (model training)
├── Flower_Recog_Model.h5          # Pre-trained model
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── flower_images/                 # Training dataset
│   ├── Lilly/
│   ├── Lotus/
│   ├── Orchid/
│   ├── Sunflower/
│   └── Tulip/
├── upload/                        # Uploaded images storage
└── sample img/                    # Sample images for testing
```

## 🧠 Model Details

### Architecture
- **Type**: Convolutional Neural Network (CNN)
- **Input Size**: 180x180 pixels
- **Output Classes**: 5 flower types
- **Training Data**: ~1000+ flower images
- **Framework**: TensorFlow/Keras

### Model Layers
- Conv2D layers for feature extraction
- MaxPooling2D layers for dimensionality reduction
- Dropout layers for regularization
- Dense layers for classification
- Softmax activation for probability distribution

### Performance
- Trained with image augmentation
- Uses batch size of 32
- Adam optimizer for training
- Categorical cross-entropy loss function

## 🔧 Configuration

### Modify Image Size
Edit `app.py` and `model.ipynb`:
```python
target_size = (180, 180)  # Change dimensions here
```

### Add More Flower Classes
1. Add images to `flower_images/NewFlower/` folder
2. Update `flower_names` list in `app.py`:
```python
flower_names = ['Lilly', 'Lotus', 'Orchid', 'Sunflower', 'Tulip', 'NewFlower']
```
3. Retrain the model using `model.ipynb`

## 📈 Improving Model Performance

### 1. **Transfer Learning** (Recommended)
Use pre-trained models like MobileNetV2, ResNet50, or EfficientNet

### 2. **Data Augmentation**
Add random rotations, flips, zoom, and brightness changes

### 3. **Collect More Data**
Gather more flower images per category for better training

### 4. **Hyperparameter Tuning**
Experiment with learning rates, batch sizes, and epochs

### 5. **Ensemble Methods**
Combine predictions from multiple models

### 6. **Data Preprocessing**
- Normalize images to [0,1] range
- Apply histogram equalization
- Remove background from images

## 🐛 Troubleshooting

### Issue: Model file not found
**Solution**: Ensure `Flower_Recog_Model.h5` is in the project root directory

### Issue: Upload folder doesn't exist
**Solution**: Create the `upload` folder manually:
```bash
mkdir upload
```

### Issue: Port 8501 already in use
**Solution**: Specify a different port:
```bash
streamlit run app.py --server.port 8502
```

### Issue: TensorFlow/Keras version conflicts
**Solution**: Install compatible versions:
```bash
pip install tensorflow==2.13.0
pip install keras==2.13.0
```

## 📝 Requirements File

Create `requirements.txt` with:
```
streamlit==1.28.1
tensorflow==2.13.0
keras==2.13.0
numpy==1.24.3
pillow==10.0.0
```

Install with:
```bash
pip install -r requirements.txt
```

## 🎯 Future Enhancements

- [ ] Add batch image upload support
- [ ] Implement model confidence threshold
- [ ] Add detailed flower information (Wikipedia/API integration)
- [ ] Create mobile app version
- [ ] Add model performance metrics display
- [ ] Implement user feedback system
- [ ] Deploy on cloud (Heroku, AWS, Google Cloud)
- [ ] Add support for more flower types
- [ ] Create REST API endpoint
- [ ] Add image cropping/preprocessing tools

## 📜 License

This project is free to use and modify. Feel free to adapt it for your needs!

## 👨‍💻 Author

Created with ❤️ for flower enthusiasts and AI learners

## 📧 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check TensorFlow/Streamlit documentation

---

**Happy Flower Classification! 🌸🌻🌷🪷🌹**

