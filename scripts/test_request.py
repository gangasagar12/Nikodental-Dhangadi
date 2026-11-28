import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.test import Client

c = Client()
try:
    r = c.get('/en/about/', follow=True)
    print("Status code:", r.status_code)
    print("Redirect chain:", r.redirect_chain)
    if r.status_code != 200:
        print("Response content:")
        print(r.content.decode('utf-8', errors='ignore')[:1500])
except Exception as e:
    import traceback
    traceback.print_exc()
