# Real-Time Hand Tracking & Gesture-Controlled Applications

A collection of real-time computer vision applications built with Python, OpenCV, and MediaPipe Hands. The project tracks hand landmarks through a webcam and uses hand positions and gestures to drive interactive applications.

## Features

- Real-time hand detection and 21-landmark visualization.
- Reusable hand-tracking module for landmark extraction, hand bounding boxes, and distance measurement.
- Finger-state detection for basic gestures.
- Virtual painting with gesture-based drawing, color selection, and erasing.
- Finger counting with visual overlays.
- Gesture-based Windows master-volume control using the distance between the thumb and index finger.
- FPS information displayed in selected applications.

## Technology Stack

| Technology | Role |
|---|---|
| Python | Application development |
| OpenCV | Webcam capture, image processing, and visual overlays |
| MediaPipe Hands | Hand detection and landmark tracking |
| NumPy | Numerical operations and value interpolation |
| PyCAW | Windows audio endpoint control |
| comtypes | COM interface access for Windows audio control |

## Project Structure

```text
.
├── HandTracking.py
├── HandTrackingModule.py
├── HandTrackingModuleGame.py
├── FingerCounter.py
├── VartiualPainter.py
├── VolumeHandControl.py
├── FingerImages/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   ├── 5.png
│   └── 6.png
├── Header/
│   ├── 1.jpg
│   ├── 2.jpg
│   ├── 3.jpg
│   └── 4.jpg
├── requirements.txt
└── .gitignore
```

## Applications and Modules

| File | Description |
|---|---|
| `HandTracking.py` | Detects hands directly with MediaPipe, draws hand landmarks, highlights a selected landmark, and displays FPS. |
| `HandTrackingModule.py` | Contains the reusable `handDetector` class for hand detection, landmark positions, bounding boxes, finger states, and distance measurement. It also includes a webcam demonstration. |
| `HandTrackingModuleGame.py` | Webcam demonstration that uses the custom hand-tracking module and displays landmark information and FPS. |
| `FingerCounter.py` | Identifies raised fingers and displays a corresponding image from `FingerImages/`. |
| `VartiualPainter.py` | Gesture-controlled drawing application with color selection and an eraser. Its interface assets are stored in `Header/`. |
| `VolumeHandControl.py` | Adjusts the Windows master volume according to the distance between the thumb tip and index-finger tip. |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Zidanselawi/Real-Time-Hand-Tracking.git
cd Real-Time-Hand-Tracking
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run an application

Connect a webcam, then run the desired script from the repository root:

```bash
python HandTracking.py
python HandTrackingModule.py
python HandTrackingModuleGame.py
python FingerCounter.py
python VartiualPainter.py
python VolumeHandControl.py
```

Run one webcam application at a time. The `VolumeHandControl.py` application is intended for Windows because it uses Windows audio APIs.

## How It Works

1. OpenCV captures frames from the webcam.
2. Each frame is converted from BGR to RGB before MediaPipe Hands processes it.
3. MediaPipe detects hand landmarks and provides normalized landmark coordinates.
4. Landmark coordinates are mapped to image-pixel positions.
5. Gesture logic interprets finger states and distances to determine application input.
6. OpenCV renders landmarks, drawing strokes, overlays, interface elements, and FPS information.

## Runtime Assets and Platform Notes

- A working webcam is required for the real-time applications.
- Keep the `FingerImages/` and `Header/` directories in the repository root; the related applications load assets from these paths.
- `VolumeHandControl.py` uses PyCAW and comtypes to access Windows audio controls.
- Each script is launched independently from the repository root.
