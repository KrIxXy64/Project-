# Password Strength Analyzer & Wordlist Generator 🔐

## 📌 Description
A Python-based cybersecurity tool that analyzes password strength using entropy-based techniques and generates custom wordlists based on user-provided information.  
Designed for **ethical security awareness and defensive testing**.

---

## 🎯 Features
- Password strength analysis using zxcvbn
- Crack-time estimation
- Security feedback and suggestions
- Custom wordlist generation
- CLI-based execution
- Ethical & educational use only

---

## 🛠️ Technologies Used
- Python 3
- zxcvbn
- argparse
- itertools

---

## 📂 Project Structure
̌(venv) sarthaksinghdangi@sarthaks-MacBook-Air password_strength_analyzer % python main.py --password MyPass123 --inputs sarthak bike dog --years 2002 2024

🔐 Password Analysis
Score (0–4): 1
Estimated Crack Time: 30 seconds
Warning: This is similar to a commonly used password.
Suggestion: Add another word or two. Uncommon words are better.
Suggestion: Capitalization doesn't help very much.

✅ Wordlist generated in output/wordlist.txt
Total words: 90
---

## ⚙️ Installation
```bash
pip install -r requirements.txt

usage 
python main.py --password MyPass123 --inputs name pet hobby --years 2000 2024

📤 Output
	•	Password score (0–4)
	•	Estimated crack time
	•	Custom wordlist saved in output/wordlist.txt

⸻

⚠️ Ethical Disclaimer

This tool is strictly for educational and defensive cybersecurity purposes.
Unauthorized or malicious usage is not intended or supported.

⸻

👤 Author

Saarthak Singh  Dangi
