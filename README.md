# 🛡️ SOC Log Analyzer (Blue Team)

Python-based **Blue Team / SOC tool** designed to analyze system and web logs
in order to **detect suspicious activity** such as brute-force attacks and web scanning.

This project is **educational and defensive**, focused on detection, analysis,
and reporting — not exploitation.

---

## 🎯 Project Objectives

- Understand **SOC and Blue Team fundamentals**
- Learn how **security incidents are detected from logs**
- Build a **realistic SOC portfolio project**
- Detect common attack patterns using **simple but effective logic**
- Generate **professional SOC reports (PDF)**

---

## 🚀 Features

### 🔐 SSH Log Analysis
- Parse SSH authentication logs
- Detect **brute-force attacks**
- Identify source IPs
- Severity: **HIGH**

### 🌐 Web Log Analysis (Apache / Nginx)
- Parse HTTP access logs
- Detect **web scanning behavior**
- Identify enumeration attempts
- Severity: **MEDIUM**

### 📊 SOC Reporting
- PDF report generation
- Severity scoring (HIGH / MEDIUM / LOW)
- Color-coded alerts (red / orange / green)
- Manager & SOC-ready output

---

## 📁 Project Structure

soc-log-analyzer/
│
├── main.py # CLI entry point
├── report.py # PDF report generation
├── requirements.txt
│
├── parser/
│ ├── init.py
│ ├── ssh.py # SSH log parser
│ └── web.py # Apache / Nginx log parser
│
├── detection/
│ ├── init.py
│ ├── bruteforce.py # SSH bruteforce detection
│ └── scan.py # Web scan detection
│
├── samples/
│ ├── auth.log # SSH log example
│ └── access.log # Web access log example
│
└── README.md

yaml
Copier le code

---

## ⚙️ Installation

```bash
git clone https://github.com/ashdeevv/soc-log-analyzer.git
cd soc-log-analyzer
pip install -r requirements.txt
Dependencies:

Python 3.x

reportlab

▶️ Usage
Analyze SSH logs (bruteforce detection)
bash
Copier le code
python3 main.py --log samples/auth.log --type ssh --output soc_report.pdf
Analyze web logs (scan detection)
bash
Copier le code
python3 main.py --log samples/access.log --type web --output soc_report.pdf
📄 PDF Report Output
The generated PDF report includes:

Report title and date

List of detected alerts

Severity level per alert

Color-coded visualization:

🔴 HIGH (Bruteforce)

🟠 MEDIUM (Web scan)

🟢 LOW (Informational)

Example:

csharp
Copier le code
[HIGH] Bruteforce detected from ip exemple (15 failed attempts)
[MEDIUM] Possible web scan from ip exemple (10 unique paths requested)
🧠 Detection Methodology
Log parsing with regular expressions

Event aggregation by source IP

Threshold-based detection

No machine learning

No real-time blocking

Detection-focused SOC approach

🎓 Use Cases
SOC / Blue Team learning

Log analysis practice

Incident detection fundamentals

Cybersecurity portfolio project

Security awareness training

📜 License
MIT License

📌 Disclaimer
This tool is provided for educational and defensive purposes only.
Do not use it on systems you do not own or have explicit authorization to analyze.

👤 Author
ashdeevv
Cybersecurity • Blue Team / SOC • Python