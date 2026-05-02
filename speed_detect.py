"""
Real-time Vehicle Speed Estimator
==================================
Ishlatish:
  MacBook kamerasi:   python3 speed_detect.py
  iPhone kamerasi:    python3 speed_detect.py --source 1

Sozlash:
  REAL_DISTANCE_M — ikkala chiziq orasidagi haqiqiy masofa (metr)
  Kamerani yo'lga perpendikulyar (to'g'ri burchakda) qo'ying
"""

import cv2
import time
import argparse
from collections import defaultdict
from ultralytics import YOLO

# ── Sozlamalar ────────────────────────────────────────────────
REAL_DISTANCE_M = 8.0     # ikkala chiziq orasidagi taxminiy masofa (metr)
VEHICLE_CLASSES = [2, 3, 5, 7]  # COCO: car, motorcycle, bus, truck
CONF_THRESHOLD  = 0.4
# ─────────────────────────────────────────────────────────────

parser = argparse.ArgumentParser()
parser.add_argument("--source", type=int, default=0)
args = parser.parse_args()

model = YOLO("yolo11n.pt")
cap   = cv2.VideoCapture(args.source)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,  1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Birinchi frameni o'qib ekran o'lchamini aniqlaymiz
ret, frame = cap.read()
if not ret:
    print("Kamera ochilmadi!")
    exit(1)

H, W = frame.shape[:2]

# Vertikal chiziqlar — yon tomonga qaratilgan kamera uchun (mashina chap→o'ng yuradi)
LINE1_X = int(W * 0.30)
LINE2_X = int(W * 0.70)

# Har bir track ID uchun holat
track_data = defaultdict(dict)  # {id: {t1, prev_cx, speed}}
speed_log  = {}                 # {id: km/h}

print("Tayyor! iPhone ni yo'lga yon tomonga qarating. Chiqish: 'q'")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # YOLO tracking — ByteTrack har mashinaga doimiy ID beradi
    results = model.track(
        frame,
        classes=VEHICLE_CLASSES,
        conf=CONF_THRESHOLD,
        tracker="bytetrack.yaml",
        persist=True,
        verbose=False,
    )

    annotated = frame.copy()

    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids   = results[0].boxes.id.cpu().numpy().astype(int)
        clss  = results[0].boxes.cls.cpu().numpy().astype(int)
        confs = results[0].boxes.conf.cpu().numpy()

        for box, tid, cls, conf in zip(boxes, ids, clss, confs):
            x1, y1, x2, y2 = map(int, box)
            cx = (x1 + x2) // 2   # markaz X
            cy = (y1 + y2) // 2   # markaz Y

            # ── Tezlik o'lchash — kesib o'tish usuli ─────────
            # Zona emas, chiziqni kesib o'tganini tekshiramiz:
            # prev_cx chiziqdan CHAP, hozir O'NG → kesib o'tdi
            data = track_data[tid]
            prev_cx = data.get("prev_cx", cx)

            # Chiziq 1 ni chapdan o'nga kesib o'tdi
            if "t1" not in data and prev_cx < LINE1_X <= cx:
                data["t1"] = time.time()

            # Chiziq 2 ni chapdan o'nga kesib o'tdi → tezlik
            if "t1" in data and "speed" not in data and prev_cx < LINE2_X <= cx:
                dt = time.time() - data["t1"]
                if dt > 0.05:
                    speed_kmh = (REAL_DISTANCE_M / dt) * 3.6
                    data["speed"] = speed_kmh
                    speed_log[tid] = speed_kmh

            data["prev_cx"] = cx  # keyingi frame uchun saqlash
            # ────────────────────────────────────────────────

            # Rangi: tezlikka qarab (yashil→sariq→qizil)
            spd = speed_log.get(tid)
            if spd is None:
                color = (200, 200, 200)   # kulrang — hali o'lchanmagan
            elif spd < 40:
                color = (50, 220, 50)     # yashil — sekin
            elif spd < 80:
                color = (30, 180, 255)    # sariq — o'rtacha
            else:
                color = (50, 50, 255)     # qizil — tez

            # Bounding box
            cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)

            # Label
            label = f"ID:{tid}"
            if spd:
                label += f"  {spd:.0f} km/h"
            cv2.putText(annotated, label, (x1, y1 - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, color, 2)

            # Markaz nuqtasi
            cv2.circle(annotated, (cx, cy), 4, color, -1)

    # ── O'lchov chiziqlari — havorang=kirish, sariq=chiqish ──
    cv2.line(annotated, (LINE1_X, 0), (LINE1_X, H), (255, 140, 0), 2)
    cv2.putText(annotated, "KIRISH", (LINE1_X + 6, 36),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 140, 0), 2)

    cv2.line(annotated, (LINE2_X, 0), (LINE2_X, H), (0, 220, 255), 2)
    cv2.putText(annotated, "CHIQISH", (LINE2_X + 6, 36),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 220, 255), 2)

    # ── Statistika ───────────────────────────────────────────
    speeds = list(speed_log.values())
    info = f"Jami: {len(speeds)} ta o'lchov"
    if speeds:
        info += f"   O'rtacha: {sum(speeds)/len(speeds):.0f} km/h   Max: {max(speeds):.0f} km/h"
    cv2.rectangle(annotated, (0, 0), (W, 36), (0, 0, 0), -1)
    cv2.putText(annotated, info, (10, 24),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Speed Detector  (q = chiqish)", annotated)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

if speed_log:
    print("\n=== Yakuniy natijalar ===")
    for tid, spd in sorted(speed_log.items()):
        print(f"  Mashina ID {tid:>3}: {spd:.1f} km/h")
    print(f"  O'rtacha: {sum(speed_log.values())/len(speed_log):.1f} km/h")
