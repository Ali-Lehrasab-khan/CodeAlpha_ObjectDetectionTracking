# Object Detection and Tracking

## Project Description

This project performs real-time object detection and tracking using a webcam. It uses YOLOv8 through the `ultralytics` package and OpenCV to display the video output.

## Features

- Detects objects from live webcam video.
- Uses YOLOv8 pretrained model.
- Displays bounding boxes on detected objects.
- Tracks objects across frames.
- Runs locally without any paid API.

## Technologies Used

- Python
- OpenCV
- YOLOv8
- ultralytics

## Installation Steps

Use Python 3.11 for this project. Python 3.14 can cause NumPy/OpenCV build errors.

```bash
python3 -m pip install -r requirements.txt
```

The YOLO model may download automatically when the program runs for the first time.

## How to Run

```bash
python3 object_detection_tracking.py
```

Press `q` to close the webcam window.

## Output Screenshots

![Object Detection Output](screenshots/output.png)
# CodeAlpha_ObjectDetectionTracking
