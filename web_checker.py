## Imports the network modules
import urllib.request

# Opens the file "links_to_test.txt"
with open("links_to_test.txt", "r", encoding="utf-8") as web_file:
    raw_lines = web_file.read().splitlines()

# Creates empty list
working_links = []

# For loop to cycle through each address line
for line in raw_lines:

# Cleans the whitespace strings
    clean_link = line.strip()

# Defines a human browser identity header
    spoof_header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        
# Packages the link and the header together into a secure urllib Request container
    web_request = urllib.request.Request(clean_link, headers=spoof_header)

# Opens a try block to handle network connectivity safely
    try:
    
# Pings the address
        response = urllib.request.urlopen(web_request, timeout=10)

# Appends the working address to working_links list
        working_links.append(clean_link)

# Except block to catch network errors so the script won't crash
    except urllib.error.HTTPError:
        continue

    except urllib.error.URLError:
        continue

# Opens a clean output text file and writes the working links out
    with open("clean_links_file", "w", encoding="utf-8") as clean_file:
        for line in working_links:
            clean_file.write(line + "\n")

print("Links processed successfully! - ZeaJ")