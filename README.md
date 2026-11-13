# Python - Projects


# Robotic Vision Target Detection: Real-Time HSV Segmentation

## Overview

A Python-based computer vision pipeline designed for real-time object tracking and segmentation. This script processes live video feeds to isolate specific colored targets (configured for red) using dynamic color space transformations. It serves as a foundational vision module for autonomous robotic applications such as object retrieval, sorting mechanisms, or target-following systems.

## Core Features

* **Real-Time Video Ingestion:** Interfaces directly with local hardware to capture and process live camera feeds frame-by-frame using `cv2.VideoCapture`.
* **Dual-Range HSV Thresholding:** Converts the BGR video stream into the Hue-Saturation-Value (HSV) color space for robust lighting invariance. It implements a dual-range masking technique to account for the red spectrum's wrap-around at the 0/180 hue boundary in OpenCV.
* **Geometric Contour Filtering:** Utilizes `cv2.findContours` to map the segmented binary mask into structural boundaries. Applies area thresholding (> 500 pixels) to actively reject background noise and false positives.
* **Spatial Bounding & Annotation:** Computes the bounding rectangle for valid contours and projects green targeting boxes along with a "Target Acquired" graphical overlay directly onto the live feed.
* **Binary Vision Debugging:** Simultaneously renders the raw visual output and the underlying binary mask (what the robot "sees"), allowing for real-time threshold calibration and debugging.

## Technical Stack

* **Language:** Python 3.x
* **Computer Vision:** `OpenCV` (`cv2`)
* **Numerical Computation:** `NumPy`

## Prerequisites

Ensure a webcam is connected/enabled and the required libraries are installed in your Python environment:

```bash
pip install opencv-python numpy
```



# Jarvis: Local Voice Automation System

## Overview

A Python-based virtual assistant designed to process natural language voice commands and automate local system operations, application launching, and web queries. This project demonstrates the integration of Speech-to-Text (STT) parsing, Text-to-Speech (TTS) synthesis, and OS-level process management.

## Core Features

* **Natural Language Parsing:** Utilizes the `speech_recognition` library (interfacing with the Google Web Speech API) to capture and transcribe live microphone input into actionable text commands.
* **Audio Feedback Loop:** Implements the `pyttsx3` engine for offline text-to-speech synthesis, providing real-time audio confirmation of executed tasks.
* **System Process Automation:** Leverages the Python `subprocess` module to programmatically spawn OS-level processes and launch local Windows binaries (e.g., Calculator, Notepad) without manual GUI interaction.
* **Dynamic Web Routing:** Uses the `webbrowser` module to parse dynamic user queries and automatically route them to Google Search or directly launch targeted platforms like YouTube.
* **Ambient Noise Calibration:** Includes dynamic thresholding to adjust for background noise levels prior to listening, ensuring higher transcription accuracy.

## Technical Stack

* **Language:** Python 3.x
* **Speech-to-Text:** `SpeechRecognition`
* **Text-to-Speech:** `pyttsx3`
* **System/Web Integration:** `subprocess`, `webbrowser`, `datetime`

## Prerequisites

To run this script locally, ensure you have the required dependencies installed. You will also need `PyAudio` to allow the script to access your local microphone.

```bash
pip install pyttsx3
pip install SpeechRecognition
pip install pyaudio
```

# Topological ORB Feature Matcher: Aerial-to-Satellite Alignment

## Overview

A Python-based computer vision pipeline designed to spatially align localized drone photography with global satellite maps. By utilizing the ORB (Oriented FAST and Rotated BRIEF) algorithm, this script extracts rotation- and scale-invariant geometric keypoints to approximate the planar coordinates of an autonomous aerial vehicle based solely on visual data.

## Core Features

* **Feature Extraction:** Implements OpenCV's ORB detector (`cv.ORB_create`) to identify up to 1,000 high-contrast keypoints and compute their binary descriptors in grayscale image space.
* **Brute-Force Matching:** Utilizes a Brute-Force Matcher (`cv.BFMatcher`) with Hamming distance metrics and cross-checking enabled to pair corresponding geometric features between the local drone feed and the global map.
* **Confidence Filtering:** Sorts matched descriptor pairs by distance and systematically filters the dataset to retain only the top 15% most confident structural matches.
* **Spatial Localization:** Applies NumPy vectorization to extract the spatial coordinates of the filtered matches and calculates their geometric mean, mathematically approximating the drone's center `(X, Y)` position on the satellite map.
* **Data Visualization:** Renders a high-resolution visual correlation map using Matplotlib (`cv.drawMatches`) to display the paired feature alignments, explicitly suppressing isolated single-point clutter for analytical clarity.

## Technical Stack

* **Language:** Python 3.x
* **Computer Vision:** `OpenCV` (`cv2`)
* **Numerical Computation:** `NumPy`
* **Data Visualization:** `Matplotlib`

## Prerequisites

Ensure the required numerical and vision libraries are installed in your Python environment:

```bash

pip install opencv-python numpy matplotlib
```
