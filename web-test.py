import requests
import concurrent.futures

target_url = "http://testphp.vulnweb.com"
wordlist_file = "common.txt"

print(f"[*] Starting FAST Web Scanner against {target_url}...")

# 1. THE WORKER INSTRUCTIONS: 
# We package our hacking logic into a function called 'check_directory'
def check_directory(word):
    try:
        response = requests.get(f"{target_url}/{word}", timeout=3)
        if response.status_code == 200:
            print(f"[+] BINGO! Hidden folder found: /{word}")
    except requests.exceptions.RequestException:
        pass # Ignore errors and keep going

# 2. PREPARE THE AMMUNITION:
# Open the file and load all 4,600+ words into a clean Python list
with open(wordlist_file, "r") as file:
    # This cool one-liner reads every line and strips the invisible "Enter" keys!
    words_to_test = [line.strip() for line in file]

print(f"[*] Armed with {len(words_to_test)} words. Firing up the threads...")

# 3. THE MULTITHREADING MAGIC:
# We hire 10 workers. The 'map' command tells them to take the 'words_to_test' 
# list and start throwing them at the 'check_directory' function 10 at a time!
with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(check_directory, words_to_test)

print("[*] Scan Complete!")