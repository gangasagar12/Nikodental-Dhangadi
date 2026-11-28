import urllib.request
import re
import sys
import ssl

sys.stdout.reconfigure(encoding='utf-8')

urls = [
    'https://nikodental.org/en/',
    'https://nikodental.org/ne/',
    'https://nikodental.org/en/about/',
    'https://nikodental.org/ne/about/',
    'https://nikodental.org/en/about/doctors/',
    'https://nikodental.org/ne/about/doctors/',
    'https://nikodental.org/en/services/',
    'https://nikodental.org/ne/services/',
    'https://nikodental.org/en/contact/',
    'https://nikodental.org/ne/contact/',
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
