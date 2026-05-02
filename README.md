# Real-Time Vehicle Speed Detector

Detect and measure vehicle speeds in real-time using YOLO11 + ByteTrack — no training required.

---

## 🇺🇸 English

### How It Works

```
iPhone/Webcam → YOLO11 detects vehicles → ByteTrack assigns unique IDs
     → Vehicle crosses BLUE line  → timer starts
     → Vehicle crosses YELLOW line → timer stops → speed = distance / time × 3.6
```

Two vertical lines appear on screen:
- **BLUE line (KIRISH)** — vehicle enters the measurement zone, timer starts
- **YELLOW line (CHIQISH)** — vehicle exits, speed calculated in km/h

Color coding by speed:
- 🟩 **Green** — under 40 km/h
- 🟦 **Blue** — 40–80 km/h  
- 🟥 **Red** — over 80 km/h
- ⬜ **Gray** — not yet measured

### Requirements

- Python 3.8+
- Webcam or iPhone (via Continuity Camera)
- macOS: grant camera permission in **System Settings → Privacy & Security → Camera**

### Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install ultralytics opencv-python
```

### Usage

```bash
# MacBook camera
python3 speed_detect.py

# iPhone camera (Continuity Camera)
python3 speed_detect.py --source 1
```

### Calibration

Edit `REAL_DISTANCE_M` in `speed_detect.py` to match the real-world distance between the two lines:

```python
REAL_DISTANCE_M = 8.0  # meters between BLUE and YELLOW lines
```

**How to measure:** Stand at the road, measure the physical distance that corresponds to the space between the two lines on screen (~1/3 to 2/3 of frame width).

### Camera Setup

Point the camera **perpendicular (90°) to the road** so vehicles move left → right across the frame. Mounting higher gives better accuracy.

### Demo

![Demo](assets/demo.png)

**Demo videos:**
- [demo1.mp4](assets/demo1.mp4)
- [demo2.mp4](assets/demo2.mp4)
- [demo3.mp4](assets/demo3.mp4)

---

## 🇺🇿 O'zbek tili

### Qanday ishlaydi

```
iPhone/Veb-kamera → YOLO11 mashinani aniqlaydi → ByteTrack har mashinaga ID beradi
     → Mashina HAVORANG chiziqdan o'tadi  → taymer boshlanadi
     → Mashina SARIQ chiziqdan o'tadi → taymer to'xtaydi → tezlik = masofa / vaqt × 3.6
```

Ekranda ikki vertikal chiziq ko'rinadi:
- **HAVORANG chiziq (KIRISH)** — mashina o'lchov zonasiga kiradi, taymer boshlanadi
- **SARIQ chiziq (CHIQISH)** — mashina chiqadi, tezlik km/h da hisoblanadi

Rang kodi:
- 🟩 **Yashil** — 40 km/h dan past
- 🟦 **Ko'k** — 40–80 km/h
- 🟥 **Qizil** — 80 km/h dan yuqori
- ⬜ **Kulrang** — hali o'lchanmagan

### O'rnatish

```bash
python3 -m venv venv
source venv/bin/activate
pip install ultralytics opencv-python
```

### Ishga tushirish

```bash
# MacBook kamerasi
python3 speed_detect.py

# iPhone kamerasi (Continuity Camera)
python3 speed_detect.py --source 1
```

### Kalibrlash

`speed_detect.py` faylida `REAL_DISTANCE_M` ni ikkala chiziq orasidagi haqiqiy masofaga (metr) o'zgartiring:

```python
REAL_DISTANCE_M = 8.0  # ikkala chiziq orasidagi masofa (metr)
```

### Kamerani qo'yish

Kamerani yo'lga **yon tomondan (90°)** qarating — mashinalar chapdan o'ngga harakatlanishi kerak.

### Demo

![Demo](assets/demo.png)

**Demo videos:** [demo1.mp4](assets/demo1.mp4) · [demo2.mp4](assets/demo2.mp4) · [demo3.mp4](assets/demo3.mp4)

---

## 🇰🇷 한국어

### 작동 원리

```
iPhone/웹캠 → YOLO11 차량 감지 → ByteTrack이 고유 ID 부여
     → 차량이 파란선 통과  → 타이머 시작
     → 차량이 노란선 통과 → 타이머 정지 → 속도 = 거리 / 시간 × 3.6
```

화면에 두 개의 수직선이 표시됩니다:
- **파란선 (KIRISH/진입)** — 차량이 측정 구간에 진입, 타이머 시작
- **노란선 (CHIQISH/退出)** — 차량이 통과 완료, km/h 계산

속도별 색상 코드:
- 🟩 **초록** — 40 km/h 미만
- 🟦 **파랑** — 40–80 km/h
- 🟥 **빨강** — 80 km/h 초과
- ⬜ **회색** — 아직 미측정

### 설치 방법

```bash
python3 -m venv venv
source venv/bin/activate
pip install ultralytics opencv-python
```

### 실행 방법

```bash
# MacBook 카메라
python3 speed_detect.py

# iPhone 카메라 (Continuity Camera)
python3 speed_detect.py --source 1
```

### 캘리브레이션

`speed_detect.py`의 `REAL_DISTANCE_M`을 두 선 사이의 실제 거리(미터)로 수정하세요:

```python
REAL_DISTANCE_M = 8.0  # 두 선 사이의 실제 거리 (미터)
```

### 카메라 설치

카메라를 도로에 **수직(90°)** 으로 설치하여 차량이 화면에서 왼쪽 → 오른쪽으로 이동하도록 합니다.

### 데모

![Demo](assets/demo.png)

**데모 영상:** [demo1.mp4](assets/demo1.mp4) · [demo2.mp4](assets/demo2.mp4) · [demo3.mp4](assets/demo3.mp4)

---

## Tech Stack

| Component | Role |
|---|---|
| [YOLO11n](https://github.com/ultralytics/ultralytics) | Vehicle detection (COCO pre-trained) |
| ByteTrack | Multi-object tracking, persistent IDs |
| OpenCV | Camera feed, frame rendering |
| Python 3.8+ | Core logic |
