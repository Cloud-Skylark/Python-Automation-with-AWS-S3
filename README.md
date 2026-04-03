# ☁️ CloudVault Backup Automation

A Python-based CLI automation tool that creates compressed local backups and optionally uploads them to AWS S3 with interactive prompts, progress tracking, and clean terminal UI.

---

## 🚀 Features

* 📁 Folder backup using custom path
* 🗜️ Automatic ZIP compression (reduce size)
* 📦 Default local backup directory
* ☁️ Optional AWS S3 upload
* 🪣 Auto bucket creation
* 🔍 Existing bucket detection
* 🎛️ Interactive CLI prompts
* 📊 Upload progress bar
* ⏳ Loading animation
* 🕒 Timestamp-based versioned backups

---

## 🖼️ Screenshots

<p align="center">
  <!-- <img src="screenshots/code.png" width="45%"> -->
  <img src="screenshots/create_backup.png" width="45%"/>
  <img src="screenshots/s3_backup.png" width="45%"/>
</p>

---

## 🏗️ Project Structure

```
Devops/
│
├── Backup_Data/
├── main.py
├── backup.py
├── s3_handler.py
├── utils.py
└── README.md
```

---

## ⚙️ Installation

```bash
pip install boto3 tqdm colorama
```

---

## ▶️ Usage

```bash
python main.py
```

---

## ☁️ AWS Setup (Optional)

```bash
aws configure
```

---

## 🛠️ Technologies Used

* Python
* boto3
* tqdm
* shutil
* threading
* CLI automation

---

## 👨‍💻 Author

Cloudy Skylark ;)
