# 🕵️‍♂️ Python Multithreaded Web Directory Scanner

## 📖 Overview
This is a lightweight, high-speed Web Directory Brute-Forcer written in Python. It is designed to help cybersecurity professionals and penetration testers discover hidden directories and files on a target web server (similar to tools like `Gobuster` or `Dirb`). 

By utilizing Python's `concurrent.futures` module, this script uses multithreading to send hundreds of HTTP requests concurrently, drastically reducing the time it takes to scan a web application.

## ✨ Features
* **Lightning Fast:** Uses `ThreadPoolExecutor` to run 100 concurrent threads.
* **External Wordlists:** Designed to parse industry-standard wordlists (like SecLists).
* **Resilient:** Built-in `try/except` error handling prevents the script from crashing during server timeouts or network connection drops.
* **Clean Output:** Automatically filters out `404 Not Found` noise and only alerts the user to `200 OK` successful hits.

## 🛠️ Requirements
* Python 3.x
* `requests` library

You can install the required library using pip:
```bash
pip install requests
```

## 🚀 Usage

Follow these steps to run the Multithreaded Web Directory Scanner:

1. **Clone the Repository:** Download or clone this project to your local machine.
2. **Download a Wordlist:** Get a dictionary file (such as `common.txt` from [SecLists](https://github.com/danielmiessler/SecLists)) and place it inside the same folder as the script.
3. **Configure the Target:** Open `web-test.py` in your text editor and update the `target_url` variable with the website you have permission to scan.
4. **Run the Script:** Open your terminal, navigate to the project folder, and execute the following command:

```bash
python web-test.py
```

## ⚠️ Disclaimer

**FOR EDUCATIONAL AND AUTHORIZED TESTING PURPOSES ONLY.**

This tool was built to help cybersecurity students and professionals test systems they legally own or have explicit, documented permission to audit.

**DO NOT** use this script against any system, network, or application without prior authorization. The developer assumes no liability and is not responsible for any misuse, damage, or legal consequences caused by the use of this tool.
