# Smart PPE Detection using YOLOv8 & Jetson Nano

This project detects whether a person is wearing essential PPE (Helmet + Safety Vest) using a camera connected to NVIDIA Jetson Nano.  
If a violation occurs:
- A snapshot image is captured  
- A Gmail alert is sent  
- A local CSV log is updated  
- The snapshot is saved inside the `violations/` folder  

This project is suitable for TA1, TA2, and End-Sem practical exams.

---

## ✅ Features
- Real-time PPE detection using YOLOv8
- Sends Gmail alerts with attached violation image
- Saves violation snapshots locally
- Logs violations in CSV format (`ppe_violation_log.csv`)
- Works with USB/CSI cameras on Jetson Nano
- Trained using Roboflow dataset

---

## ✅ Dataset Used
Roboflow Dataset (Forked & Used):  
https://universe.roboflow.com/pa-zleha/ppe-detection-2-enbvy

Format exported from Roboflow: **YOLOv5 PyTorch**  
Used for YOLOv8 training in Google Colab.

---

## ✅ Folder Structure

Smart-PPE-Detection-JetsonNano/
│
├── ppe_detect_email.py # main detection + email + log code
├── requirements.txt # dependencies
├── README.md # documentation file
├── best.pt # trained YOLO model (optional)
├── ppe_training.ipynb # the google collab model training notebook
└── violation_log.csv


---

## ✅ How to Run (Jetson Nano)

1️⃣ Clone the repository

```bash
git clone https://github.com/<your-username>/Smart-PPE-Detection-JetsonNano.git
cd Smart-PPE-Detection-JetsonNano
```

2️⃣ Create Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

3️⃣ Test Gmail email functionality

```bash
python3 test_email.py
```

4️⃣ Run Real-Time PPE Detection

```bash
python3 ppe_detect_email.py
```

✅ Gmail Setup (Important)

```bash
Open https://myaccount.google.com/security
Enable 2-Step Verification
Open: https://myaccount.google.com/apppasswords
Create new App Password
Copy the 16-character code (no spaces)
Paste it inside EMAIL_PASS in your code:
```

```bash
EMAIL_USER = "harshilkp2005@gmail.com"
EMAIL_PASS = "pnwgnprmruykuylA"
EMAIL_TO   = "harshilkp2005@gmail.com"
```
