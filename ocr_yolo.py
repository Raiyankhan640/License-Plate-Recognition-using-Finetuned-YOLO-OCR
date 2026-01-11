import cv2
import numpy as np
from ultralytics import YOLO
import easyocr
import re
from collections import defaultdict, deque

model = YOLO("license_plate_best.pt")
reader = easyocr.Reader(['en'])

#regex pattern for license plates (example for US plates)
plate_pattern = re.compile(r'^[A-Z]{2}[0-9]{2}[A-Z]{3}$')