# Logo-Detector
Logo Detector
# Logo-Detector: PPE & Safety Gear Compliance Detector

A computer vision project designed to verify whether workers on site are wearing required Personal Protective Equipment (PPE)—specifically **safety helmets** and **striped reflective jackets**—using camera feeds, images, or video streams.

## 🛡️ What It Detects

- **Safety Helmets / Hard Hats:** Checks for head protection compliance in active work zones.
- **Striped Reflective Jackets (Hi-Vis Gear):** Identifies high-visibility vests/jackets with reflective striping for low-light and vehicle-area safety.
- **Compliance Status (Optional):** Flags missing gear or partial compliance for supervisor review or logging.

## 🌟 Positive & Practical Use Cases

- **Construction & Infrastructure Sites:** Helps safety officers monitor entry gates and high-risk zones without manual checklists.
- **Warehouses & Logistics Yards:** Improves visibility checks around forklifts, loading docks, and night shifts.
- **Factories, Mining & Utilities:** Supports proactive hazard prevention and earlier intervention before accidents happen.
- **Safety Audits & Training:** Generates summary logs or annotated clips for toolbox talks and compliance reviews.

## ✨ Features

- Real-time detection on webcam, RTSP/CCTV streams, images, or recorded video *(customize to match your pipeline)*
- Visual bounding boxes and labels for helmets and reflective stripes
- Configurable confidence thresholds to reduce false positives
- Ready for alert hooks, CSV/JSON logging, or dashboard integration

## 🛠️ Tech Stack

- **Python 3.x**
- **OpenCV** (`opencv-python`) – frame capture, drawing, and video I/O
- **Deep Learning / Vision Framework** – e.g., Ultralytics YOLO or PyTorch *(update to match your model)*

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/Jack01-star/Logo-Detector.git](https://github.com/Jack01-star/Logo-Detector.git)
cd Logo-Detector
