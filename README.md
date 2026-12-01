# Vision2026

## Overview

This project was developed by **Bohlebots Atlantis** for the **RoboCup World Championship 2026** in **Incheon, South Korea**.

The repository contains the vision software used on the robot. The software is specifically designed for the hardware configuration described below and is **not intended to run unchanged on other systems**.

> **Note:** This README documents the hardware and software environment used during development. It is intended as a reference for reproducing the development setup and avoiding common installation issues rather than as a universal installation guide.

---

# Hardware

## Main Hardware

* Raspberry Pi 5
* Raspberry Pi AI Kit (Hailo-8L AI Accelerator, 13 TOPS)

## Cameras

* 2 × Arducam OV5647 5MP Ultra Wide Fisheye Camera

Camera:
https://botland.de/kameras-fur-raspberry-pi/23589-ov5647-5mpx-ultra-weitwinkel-fisheye-kamera-fur-raspberry-pi-arducam-b0428.html

---

# Software Environment

The project was developed and tested using:

| Software        | Version                                     |
| --------------- | ------------------------------------------- |
| Raspberry Pi OS | Raspberry Pi OS (64-bit) Debian Trixie      |
| HailoRT         | **4.21.0**                                  |
| Docker          | Latest available version                    |
| DeGirum PySDK   | **0.20.0**                                  |
| Ultralytics     | Latest available version during development |

---

# Installation Notes

## Raspberry Pi AI Setup

Start by following the official Raspberry Pi AI installation guide:

https://www.raspberrypi.com/documentation/computers/ai.html

This installs the required Hailo software stack for the Raspberry Pi.

---

## HailoRT Version

⚠️ **Important**

The installed **HailoRT version must match the version used when compiling the model**.

For this project:

```
HailoRT 4.21.0
```

If the runtime version and the compilation version do not match, the model may load successfully but **no objects will be detected**.

---

## Python Environment

Create the virtual environment using:

```bash
python3 -m venv .venv --system-site-packages
```

The `--system-site-packages` option is required so that **Picamera2** is available inside the virtual environment.

---

## Install DeGirum

Installation guide:

https://community.hailo.ai/t/user-guide-4-simplifying-instance-segmentation-on-a-hailo-device-using-degirum-pysdk/10715?page=2

Install version **0.20.0** explicitly:

```bash
pip install degirum==0.20.0
```

> **Important:** All versions newer than **0.20.0** require a paid license.

---

# Model Compilation

The YOLO model was compiled using the **Hailo AI Software Suite Docker (2026-07)**.

Download:

https://hailo.ai/developer-zone/software-downloads/?product=ai_accelerators&device=hailo_8_8l

---

## Docker Installation

Verify Docker:

```bash
docker --version
```

If Docker is not installed:

```bash
sudo apt update
sudo apt install docker.io -y

sudo usermod -aG docker $USER
newgrp docker
```

---

## Start the Docker Environment

Extract the downloaded archive:

```bash
unzip hailo_ai_sw_suite_*.zip

cd hailo_ai_sw_suite_*

./hailo_ai_sw_suite_docker_run.sh
```

Copy all required files (ONNX model, calibration images, etc.) into the directory:

```
shared_with_docker/
```

---

## Compile YOLOv8 Segmentation

Compile command:

```bash
hailomz compile yolov8n_seg \
    --ckpt=best.onnx \
    --hw-arch hailo8l \
    --calib-path ./Images/ \
    --classes 5 \
    --performance
```

The generated `.hef` file can then be used on the Raspberry Pi with the matching HailoRT version.

---

# Training Information

| Setting            | Value       |
| ------------------ | ----------- |
| Model              | YOLOv8n-seg |
| Input Size         | 384 × 384   |
| Classes            | 5           |
| Epochs             | 100–150     |
| Training Framework | Ultralytics |

---

# Known Issues

## No detections although the model loads

Cause:

* HailoRT version does not match the version used during model compilation.

Solution:

* Recompile the model using the correct Hailo AI Software Suite version or install the matching HailoRT version.

---

## Picamera2 cannot be imported

Cause:

The virtual environment was created without:

```bash
--system-site-packages
```

Solution:

Recreate the virtual environment using:

```bash
python3 -m venv .venv --system-site-packages
```

---

## DeGirum requests a license

Cause:

A newer version than **0.20.0** was installed.

Solution:

```bash
pip uninstall degirum
pip install degirum==0.20.0
```

---

# Notes

The software is tightly coupled to the hardware configuration used during RoboCup 2026.

Although parts of the project can be reused, the repository is **not designed to be copied directly to different hardware platforms without modification**.

This README serves as documentation of the development environment and records the software versions and installation steps that were verified to work during the project.


