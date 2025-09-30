# save as detect_hash.py and run with: python detect_hash.py
import hashlib

h = "073403c8a58a1f80d943455fb30724b9"

def is_hex_32(s):
    return len(s) == 32 and all(c in "0123456789abcdef" for c in s.lower())

print("Looks like 32-char hex:", is_hex_32(h))
print("Most likely: MD5 (128-bit hex).")

# Example: quick dictionary check (requires 'wordlist.txt' with candidate passwords)
try:
    with open("wordlist.txt","r",encoding="utf-8") as f:
        for line in f:
            pw = line.strip()
            if hashlib.md5(pw.encode()).hexdigest() == h:
                print("Found plaintext:", pw)
                break
        else:
            print("No match found in wordlist.txt")
except FileNotFoundError:
    print("No wordlist.txt found — create one to try a dictionary check.")
