"""
Videodagi yuzlarni avtomatik xiralashtirib, MP4 ga o'giradi.
Ishlatish: python3 blur_faces.py input.mov output.mp4
"""

import cv2
import sys
import os

def blur_faces(input_path, output_path):
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cap = cv2.VideoCapture(input_path)
    fps    = cap.get(cv2.CAP_PROP_FPS) or 30
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total  = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*"mp4v"),
                          fps, (width, height))

    print(f"{os.path.basename(input_path)}: {total} frame, {fps:.0f} fps")
    blurred_count = 0

    for i in range(total):
        ret, frame = cap.read()
        if not ret:
            break

        gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))

        for (x, y, w, h) in faces:
            roi = frame[y:y+h, x:x+w]
            frame[y:y+h, x:x+w] = cv2.GaussianBlur(roi, (51, 51), 20)
            blurred_count += 1

        out.write(frame)

        if (i + 1) % 100 == 0:
            print(f"  {i+1}/{total} ({(i+1)/total*100:.0f}%)")

    cap.release()
    out.release()
    print(f"Tayyor! Yuzlar: {blurred_count} ta. Saqlandi: {output_path}")

if __name__ == "__main__":
    blur_faces(sys.argv[1], sys.argv[2])
