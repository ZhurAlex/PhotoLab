import cv2
import os

FOLDER = "Photos/RockPaperScissors/Scissors"
PREFIX = "scissors_"

def picture_to_square(cap, frame):
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    size = min(width, height)
    x_start = (width - size) // 2
    y_start = (height - size) // 2
    x_end = x_start + size
    y_end = y_start + size
    return frame[y_start:y_end, x_start:x_end]


def start_photosession():
    cap = cv2.VideoCapture(0)


    os.makedirs(FOLDER, exist_ok=True)
    count = len(os.listdir(FOLDER))

    while True:
        ret, frame = cap.read()
        square_frame = picture_to_square(cap, cv2.flip(frame, 1))
        cv2.imshow('PhotoLab', square_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == 32:
            filename = f"{FOLDER}/{PREFIX}{count}.jpg"
            cv2.imwrite(filename, square_frame)
            count += 1
            print(f"Photo {filename} saved")

    cap.release()
    cv2.destroyAllWindows()

start_photosession()