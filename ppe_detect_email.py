#!/usr/bin/env python3
import cv2
import smtplib, ssl
from ultralytics import YOLO
from email.message import EmailMessage
import time, os, csv
from datetime import datetime

# ---------- CONFIG ----------
WEIGHTS_PATH = "/home/harshil/jetson/best.pt"   # Your model path
EMAIL_USER = "harshilkp2005@gmail.com"
EMAIL_PASS = "pnwgnprmruykuylA"
EMAIL_TO   = "harshilkp21@gmail.com"

# ---------- MODEL ----------
model = YOLO(WEIGHTS_PATH)
print("✅ Model loaded successfully!")

# ---------- CAMERA ----------
cap = cv2.VideoCapture(0)  # Change to 1 if using USB camera
last_alert_time = 0
alert_cooldown = 30  # seconds between alerts

# ---------- LOG FILE ----------
log_file = "violation_log.csv"
if not os.path.exists(log_file):
    with open(log_file, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Detected Classes", "Violation Type", "Image Path"])
print("🧾 Log file initialized.")

# ---------- EMAIL FUNCTION ----------
def send_email(image_path, violation_reason):
    msg = EmailMessage()
    msg["Subject"] = "⚠ PPE Violation Detected!"
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO
    msg.set_content(f"PPE violation detected: {violation_reason}. See attached image.")
    with open(image_path, "rb") as f:
        msg.add_attachment(f.read(), maintype="image", subtype="jpeg", filename="violation.jpg")

    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ctx) as s:
        s.login(EMAIL_USER, EMAIL_PASS)
        s.send_message(msg)
        print("📩 Email alert sent!")

# ---------- LOG FUNCTION ----------
def log_violation(detected_classes, violation_reason, image_path):
    with open(log_file, mode='a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ", ".join(detected_classes),
            violation_reason,
            image_path
        ])
    print(f"🧾 Logged violation: {violation_reason}")

# ---------- DETECTION LOOP ----------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(frame, stream=True, imgsz=640)
    for r in results:
        boxes = r.boxes
        names = model.names
        detected_classes = [names[int(cls)] for cls in boxes.cls]

        # Draw detections
        annotated = r.plot()

        # If person present but missing safety gear → violation
        if "person" in detected_classes:
            has_helmet = "helmet" in detected_classes or "hardhat" in detected_classes
            has_vest = "vest" in detected_classes or "safety_vest" in detected_classes

            violation_reason = None
            if not has_helmet and not has_vest:
                violation_reason = "No Helmet and No Vest"
            elif not has_helmet:
                violation_reason = "No Helmet"
            elif not has_vest:
                violation_reason = "No Vest"

            if violation_reason and (time.time() - last_alert_time > alert_cooldown):
                img_path = f"violation_{int(time.time())}.jpg"
                cv2.imwrite(img_path, frame)
                send_email(img_path, violation_reason)
                log_violation(detected_classes, violation_reason, os.path.abspath(img_path))
                last_alert_time = time.time()

    cv2.imshow("PPE Detection", annotated)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
