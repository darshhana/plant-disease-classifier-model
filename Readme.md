# 🌱 Intelligent Sprinkling System

An AI-powered plant disease detection and intelligent irrigation system that uses computer vision to identify plant diseases and provide automated watering/pesticide recommendations.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Model Details](#model-details)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

The Intelligent Sprinkling System is a comprehensive solution that combines deep learning with IoT to create an automated plant care system. The system can:

1. **Capture and analyze plant leaf images** using a camera
2. **Detect plant diseases** using a trained DenseNet121 CNN model
3. **Provide intelligent recommendations** for watering and pesticide application
4. **Log predictions** for system optimization
5. **Store images** for future analysis and model improvement

## ✨ Features

- 🔍 **Real-time Disease Detection**: Identifies 15 different plant diseases across 3 crop types (Pepper, Potato, Tomato)
- 🧠 **Advanced AI Model**: Uses DenseNet121 architecture with transfer learning
- 📱 **RESTful API**: Flask-based web service for easy integration
- 📊 **Data Logging**: Comprehensive prediction logging and image storage
- 🌐 **Scalable Architecture**: Designed for IoT deployment and edge computing
- 📈 **Model Optimization**: TensorFlow Lite model for efficient deployment

## 🏗️ System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  Capture Leaf   │───▶│  CNN Model       │───▶│  Predicted      │
│  Image          │    │  DenseNet121     │    │  Disease        │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                                                         ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  Pesticide/Water│◀───│  Intelligent     │◀───│  Flask API      │
│  Recommendation │    │  Sprinkler       │    │  /upload        │
└─────────────────┘    │  System          │    └─────────────────┘
                       └──────────────────┘              │
                                                         ▼
                                                ┌─────────────────┐
                                                │  Save Image &   │
                                                │  Log Prediction │
                                                └─────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/intelligent-sprinkling-system.git
cd intelligent-sprinkling-system
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
python app.py
```

The server should start on `http://localhost:5000`

## 📖 Usage

### Starting the Server

```bash
python app.py
```

The Flask API will be available at:
- **Local**: `http://localhost:5000`
- **Network**: `http://0.0.0.0:5000`

### Making API Calls

#### Upload Image for Disease Detection

```bash
curl -X POST http://localhost:5000/upload \
  -H "Content-Type: application/json" \
  -d '{
    "image": "base64_encoded_image_data",
    "prediction": "disease_prediction_result"
  }'
```

#### Example Python Client

```python
import requests
import base64
import json

# Load and encode image
with open('leaf_image.jpg', 'rb') as f:
    image_data = base64.b64encode(f.read()).decode('utf-8')

# Prepare payload
payload = {
    'image': image_data,
    'prediction': 'Tomato_Early_blight'
}

# Send request
response = requests.post('http://localhost:5000/upload', json=payload)
print(response.json())
```

## 📚 API Documentation

### Endpoints

#### POST `/upload`

Uploads an image and prediction data to the system.

**Request Body:**
```json
{
  "image": "base64_encoded_image_string",
  "prediction": "disease_prediction_string"
}
```

**Response:**
```json
{
  "message": "Upload successful"
}
```

**Error Response:**
```json
{
  "error": "Invalid payload"
}
```

**Status Codes:**
- `200`: Success
- `400`: Bad Request (invalid payload)

## 🤖 Model Details

### Architecture: DenseNet121

The system uses a DenseNet121-based CNN model with the following characteristics:

- **Input Size**: 64x64x3 (RGB images)
- **Base Model**: DenseNet121 with ImageNet weights
- **Custom Layers**: 
  - Global Average Pooling
  - Batch Normalization
  - Dropout (0.5)
  - Dense layer (256 units, ReLU)
  - Output layer (15 classes, softmax)

### Supported Disease Classes

The model can detect the following diseases:

#### Pepper (Bell Pepper)
- `Pepper__bell___Bacterial_spot`
- `Pepper__bell___healthy`

#### Potato
- `Potato___Early_blight`
- `Potato___Late_blight`
- `Potato___healthy`

#### Tomato
- `Tomato_Bacterial_spot`
- `Tomato_Early_blight`
- `Tomato_Late_blight`
- `Tomato_Leaf_Mold`
- `Tomato_Septoria_leaf_spot`
- `Tomato_Spider_mites_Two_spotted_spider_mite`
- `Tomato__Target_Spot`
- `Tomato__Tomato_YellowLeaf__Curl_Virus`
- `Tomato__Tomato_mosaic_virus`
- `Tomato_healthy`

### Model Performance

- **Training Accuracy**: ~72%
- **Validation Accuracy**: ~72%
- **Model Size**: Optimized for edge deployment
- **Inference Time**: <1 second per image

### Model Files

- `MODELS/model.tflite`: TensorFlow Lite model for edge deployment
- `dense121_model_trained.ipynb`: Jupyter notebook with training code

## 📁 Project Structure

```
intelligent-sprinkling-system/
├── app.py                          # Flask API server
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── dense121_model_trained.ipynb    # Model training notebook
├── MODELS/
│   └── model.tflite               # TensorFlow Lite model
└── uploads/                       # Directory for uploaded images
```

### File Descriptions

- **`app.py`**: Main Flask application with API endpoints
- **`requirements.txt`**: Python package dependencies
- **`dense121_model_trained.ipynb`**: Complete model training pipeline
- **`MODELS/model.tflite`**: Optimized model for deployment
- **`uploads/`**: Storage directory for uploaded images

## 🔧 Development

### Training the Model

1. Open `dense121_model_trained.ipynb` in Jupyter
2. Update the dataset path in the notebook
3. Run all cells to train the model
4. The trained model will be saved as `model.h5`
5. Convert to TensorFlow Lite using the provided code

### Adding New Disease Classes

1. Update the `disease_types` list in the notebook
2. Retrain the model with new data
3. Update the API documentation
4. Test with new classes

### Customizing the API

The Flask API can be extended with additional endpoints:

```python
@app.route('/predict', methods=['POST'])
def predict():
    # Add prediction endpoint
    pass

@app.route('/health', methods=['GET'])
def health():
    # Add health check endpoint
    return jsonify({"status": "healthy"})
```

## 🚀 Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

```bash
# Using Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Using Docker (create Dockerfile)
docker build -t intelligent-sprinkling .
docker run -p 5000:5000 intelligent-sprinkling
```

### Environment Variables

Create a `.env` file for configuration:

```env
FLASK_ENV=production
UPLOAD_DIR=uploads
MODEL_PATH=MODELS/model.tflite
```

## 🧪 Testing

### Manual Testing

1. Start the server: `python app.py`
2. Use the provided Python client example
3. Check the `uploads/` directory for saved images
4. Verify logs in the console

### Automated Testing

```python
import unittest
import requests

class TestAPI(unittest.TestCase):
    def test_upload_endpoint(self):
        # Add test cases
        pass
```

## 📊 Performance Monitoring

The system logs all predictions and saves images for:
- Model performance analysis
- Data collection for retraining
- System optimization
- Debugging and troubleshooting

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Commit your changes: `git commit -m 'Add feature'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to functions
- Include tests for new features
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- PlantVillage dataset for training data
- TensorFlow and Keras for deep learning framework
- Flask for web API framework
- DenseNet architecture for efficient feature extraction

## 📞 Support

For questions, issues, or contributions:

- Create an issue on GitHub
- Contact the development team
- Check the documentation for common solutions

## 🔮 Future Enhancements

- [ ] Real-time camera integration
- [ ] Mobile app for field use
- [ ] Weather data integration
- [ ] Advanced irrigation scheduling
- [ ] Multi-language support
- [ ] Cloud deployment options
- [ ] IoT sensor integration
- [ ] Automated reporting system

---

**Built with ❤️ for sustainable agriculture**