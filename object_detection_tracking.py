import cv2
from ultralytics import YOLO


def main():
    model = YOLO("yolov8n.pt")
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Could not open webcam.")
        return

    print("Object detection started. Press q to quit.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Could not read frame.")
            break

        results = model.track(frame, persist=True, verbose=False)
        frame = results[0].plot()

        cv2.imshow("Object Detection and Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
