# Real-Time Hand Tracking

A collection of real-time computer vision applications built with Python, OpenCV, and MediaPipe Hands. The project detects hand landmarks from a webcam and uses hand gestures to interact with visual applications and system controls.

## Features

- Real-time hand detection and landmark visualization.
- A reusable hand-tracking module that exposes landmark positions and a hand bounding box.
- Finger-state detection for basic hand gestures.
- Virtual painting controlled by index- and middle-finger gestures.
- Finger counting with image overlays.
- Volume control through the distance between the thumb and index finger (Windows-specific).

## Technology Stack

- Python
- OpenCV
- MediaPipe
- NumPy
- PyCAW and comtypes (for Windows audio control)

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
│   └── ...
└── Header/
    ├── 1.jpg
    └── ...
```

## Applications

| File | Description |
|---|---|
| `HandTracking.py` | Uses MediaPipe Hands directly to detect hands, draw landmarks, highlight landmark 15, and display FPS. |
| `HandTrackingModule.py` | Reusable `handDetector` class for hand detection, landmark extraction, bounding-box calculation, finger-state detection, and distance measurement. |
| `HandTrackingModuleGame.py` | Basic webcam demonstration using the custom hand-tracking module. |
| `FingerCounter.py` | Determines the number of raised fingers and displays a corresponding image from `FingerImages/`. |
| `VartiualPainter.py` | Virtual drawing application with gesture-based color selection, drawing, and erasing. Uses images from `Header/`. |
| `VolumeHandControl.py` | Adjusts the Windows master audio volume based on the distance between the thumb tip and index-finger tip. |

## Requirements

Install the project dependencies:

```bash
pip install -r requirements.txt
```

For the volume-control application, the project also uses PyCAW and comtypes to access Windows audio controls. This application is intended for Windows.

## Running the Applications

Connect a webcam, activate your Python environment, and run an application from the project root:

```bash
python HandTracking.py
python HandTrackingModule.py
python FingerCounter.py
python VartiualPainter.py
python VolumeHandControl.py
```

`HandTrackingModuleGame.py` is also a standalone demonstration script:

```bash
python HandTrackingModuleGame.py
```

Run one application at a time because each script accesses the webcam.

## How It Works

1. OpenCV captures frames from the webcam.
2. The frame is converted from BGR to RGB before being passed to MediaPipe Hands.
3. MediaPipe detects hand landmarks and returns normalized landmark coordinates.
4. The project converts landmark coordinates to image-pixel positions.
5. Gesture logic uses selected landmark positions to identify raised fingers, measure distances, and trigger application actions.
6. OpenCV draws landmarks, overlays, interface elements, and FPS information.

## Important Notes

- A working webcam is required for the real-time applications.
- `FingerImages/` and `Header/` are runtime assets and must remain in the project directory.
- `VolumeHandControl.py` relies on Windows audio APIs and is not a cross-platform volume-control implementation.
- The current code has some implementation limitations identified during review. In particular, `findPosition()` returns both a landmark list and a bounding box, while `FingerCounter.py` and `HandTrackingModuleGame.py` do not unpack that return value consistently. These scripts may therefore fail as currently written.
- The camera-read result is not consistently checked before frames are processed. Camera failures or an unavailable frame may cause runtime errors.
- The code has been documented without modifying its original implementation.

## Project Scope

This repository contains practical demonstrations of hand tracking and gesture-based interaction using classical computer vision tools and MediaPipe. It is intended as a learning and portfolio project.
