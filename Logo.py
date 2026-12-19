from ultralytics import YOLO

# Load your custom trained model
model = YOLO('best.pt') 

# Run detection on a video or webcam (source=0 is default webcam)
results = model.predict(source=0, show=True, conf=0.5)
# Absolute path use karein taaki confusion na ho
#model.train(data=r'E:\vs code files\OpenCV_Projects\Logo_Dataset\My First Project.yolo26\data.yaml', epochs=50, imgsz=640, device='cpu')
