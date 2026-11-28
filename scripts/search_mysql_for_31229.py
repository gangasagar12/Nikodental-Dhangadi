import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.stdout.reconfigure(encoding='utf-8')

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    cursor.execute("SHOW TABLES")
    tables = [row[0] for row in cursor.fetchall()]

print(f"Searching {len(tables)} tables in database for 31229 / ३१२२९...")

for table in tables:
    with connection.cursor() as cursor:
        cursor.execute(f"DESCRIBE `{table}`")
        columns = [row[0] for row in cursor.fetchall() if 'char' in row[1] or 'text' in row[1]]
        
        for col in columns:
            cursor.execute(f"SELECT `{col}` FROM `{table}` WHERE `{col}` LIKE '%31229%' OR `{col}` LIKE '%३१२२९%'")
            rows = cursor.fetchall()
            if rows:
                print(f"[FOUND] Table `{table}`, Column `{col}` has {len(rows)} matches:")
                for r in rows:
                    print(f"   -> {repr(r[0][:150])}")
print("Database search complete.")
