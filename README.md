# 🧹 AutoFileSanitize

An automated Python script to scan directories, detect empty (zero-byte) files, and remove them with detailed logging support.

---

## 🚀 Features

* 🔍 Recursively scans directories
* 🗑️ Automatically deletes empty (0-byte) files
* 📊 Displays total files scanned and deleted
* 📝 Generates detailed log files
* ⏱️ Runs automatically at scheduled intervals
* 📁 Stores logs in a separate `logs/` folder

---

## 🛠️ Tech Stack

* Python 3
* Modules used:

  * `os`
  * `sys`
  * `time`
  * `schedule`

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/AutoFileSanitize.git
cd AutoFileSanitize
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the script with directory path:

```bash
python AutoFileSanitize.py <Directory_Path>
```

### Example:

```bash
python AutoFileSanitize.py D:\MyFolder
```

---

## ⏳ Scheduling

Currently set to run every **1 minute** (for testing):

```python
schedule.every(1).minutes.do(DirectoryScanner, sys.argv[1])
```

You can change it to hourly:

```python
schedule.every(1).hour.do(DirectoryScanner, sys.argv[1])
```

---

## 📝 Log Files

* Logs are automatically stored in:

```
logs/
```

* Example log:

```
AutoFileSanitizeTue_Jul_09_10_30_00.log
```

* Contains:

  * Total files scanned
  * Total empty files deleted
  * Timestamp

---

## ⚠️ Important Notes

* Make sure you provide a **valid directory path**
* Deleted files cannot be recovered
* Requires proper file permissions

---

## 📌 Future Improvements

* GUI version
* Backup before deletion
* Email notification system
* File size filtering options

---

## 👨‍💻 Author

**Harshad Ashok Gangarde**

---
