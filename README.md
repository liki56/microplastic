#  Microplastic Detection in Water

This project uses a **YOLOv8 deep learning model** to detect **microplastics in water samples**.  
It provides a **web interface** where users can upload water images and check if the sample is **suitable for drinking or not**.

---

##  Features
- Upload water sample images directly in the browser.
- Detect microplastics using a trained YOLOv8 model.
- Dynamic image display with detection results.
- Tailwind CSS styled UI with clean, responsive design.
- Simple drinking water suitability message:
  -  **Suitable for drinking** (no microplastics detected).
  -  **Not suitable for drinking** (microplastics detected).

---

## Project Structure
```
MiniProject/
│
├── model/
│   └── train22/weights/best.pt   # Trained YOLOv8 model weights
│
├── Resources/
│   └── 3_Testing/                # Test images
│
├── static/                       # CSS, JS, and uploaded result files
│
├── templates/
│   └── index.html                # Frontend UI
│
├── app.py                        # Flask backend
└── README.md                     # Project documentation
```

---

## ⚙Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/ibesuperv/Microplastics-detection.git
cd Microplastics-detection
```
### 2. Install dependencies
```bash
pip install ultralytics opencv-python
```

### 3. Run the Flask app
```bash
python app.py
```

App will run at: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---
## Usage
1. Open the app in a browser.
2. Upload a water sample image (.jpg, .png, .jpeg).
3. Wait for detection results.
4. The page will show:
   - The uploaded image with detection boxes (if any).
   - A message: "Suitable for Drinking" or "Not Suitable for Drinking".

---
## Model and Dataset
- **Model**: YOLOv8 (Ultralytics)  
- **Trained on**: [Kaggle Microplastics Dataset](https://www.kaggle.com/datasets/imtkaggleteam/microplastic-dataset-for-computer-vision)  
- **Training Platform**: Google Colab with T4 GPU  
- **Training Notebook**: [Colab Link](https://colab.research.google.com/drive/14T0IYoGNf2OMkdKJrqLzFoNt4M1gppRF?usp=sharing)  

---
## Demo  
 Check out the project in action:  
[![Watch the video](https://img.shields.io/badge/Watch-Demo-blue?logo=vimeo)](https://vimeo.com/1117379901?share=copy)

---

## Deployment

### Local run (Windows PowerShell)
```powershell
python -m venv .venv
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_DEBUG="1"  # optional
$env:PORT="8080"      # optional
python app.py
```
Then open `http://localhost:8080`.

### Docker (recommended)
Ensure the model weights exist at `model/train22/weights/best.pt`.

Build the image:
```powershell
docker build -t microplastics:latest .
```
Run the container:
```powershell
docker run --rm -p 8080:8080 \
  -e PORT=8080 -e HOST=0.0.0.0 \
  -v ${PWD}/static/uploads:/app/static/uploads \
  -v ${PWD}/static/results:/app/static/results \
  microplastics:latest
```
Visit `http://localhost:8080`.

Deploying to cloud (e.g., Azure Web App for Containers, AWS ECS, Fly.io) only requires pushing this image and setting `PORT` to 8080.
