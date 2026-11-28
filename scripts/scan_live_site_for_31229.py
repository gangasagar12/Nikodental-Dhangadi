import urllib.request
import re
import sys
import ssl

sys.stdout.reconfigure(encoding='utf-8')

urls = [
    'https://carefirstdental.org/en/',
    'https://carefirstdental.org/ne/',
    'https://carefirstdental.org/en/about/',
    'https://carefirstdental.org/ne/about/',
    'https://carefirstdental.org/en/about/doctors/',
    'https://carefirstdental.org/ne/about/doctors/',
    'https://carefirstdental.org/en/services/',
    'https://carefirstdental.org/ne/services/',
    'https://carefirstdental.org/en/contact/',
    'https://carefirstdental.org/ne/contact/',
]

ctx = ssl._create_unverified_context()

found_any = False
for url in urls:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            html = resp.read().decode('utf-8')
        
        matches_en = re.findall(r'.{0,50}31229.{0,50}', html)
        matches_ne = re.findall(r'.{0,50}३१२२९.{0,50}', html)
        
        if matches_en or matches_ne:
            found_any = True
            print(f"\n[FOUND ON {url}]")
            for m in matches_en:
                print(f"   EN: {m.strip()}")
            for m in matches_ne:
                print(f"   NE: {m.strip()}")
        else:
            print(f"[CLEAN] {url}")
    except Exception as e:
        print(f"[ERR] {url}: {e}")

if not found_any:
    print("\nNo occurrences of 31229 or ३१२२९ found on scanned pages!")
