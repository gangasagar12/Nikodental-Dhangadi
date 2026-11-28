import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.stdout.reconfigure(encoding='utf-8')

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from main.models import Doctor, SEOFAQ, Testimonial, SiteSettings, AboutPageSettings

print("=== DOCTORS ===")
for d in Doctor.objects.all():
    if "subash" in d.name.lower():
        print(">>> FOUND SUBASH BANJADE:")
        print(f"ID: {d.id}, Name: {d.name}")
        print(f"NMC: {d.nmc_number}")
        print(f"Qualifications: {d.qualifications}")
        print(f"Qualifications_ne: {getattr(d, 'qualifications_ne', None)}")
        print(f"Bio: {d.bio}")
        print(f"Bio_ne: {getattr(d, 'bio_ne', None)}")
        print(f"Certifications: {d.certifications}")
        print(f"Certifications_ne: {getattr(d, 'certifications_ne', None)}")


import polib
mo_path = BASE_DIR / 'locale' / 'ne' / 'LC_MESSAGES' / 'django.mo'
if mo_path.exists():
    mo = polib.mofile(str(mo_path))
    print(f"\n=== INSPECTING {mo_path} ({len(mo)} entries) ===")
    for entry in mo:
        if "31229" in entry.msgid or "31229" in entry.msgstr or "३१२२९" in entry.msgstr or "32524" in entry.msgid:
            print(f"MSGID: {repr(entry.msgid)}")
            print(f"MSGSTR: {repr(entry.msgstr)}")


print("\n=== TESTIMONIALS containing 31229 ===")
for t in Testimonial.objects.filter(clinical_journey__icontains="31229"):
    print(f"Testimonial #{t.id}: {t.patient_name} -> {t.clinical_journey}")

print("\n=== SITE SETTINGS ===")
ss = SiteSettings.objects.first()
if ss:
    for field in ss._meta.fields:
        val = getattr(ss, field.name)
        if val and ("31229" in str(val) or "३१२२९" in str(val)):
            print(f"SiteSettings {field.name}: {val}")

print("\n=== ABOUT PAGE SETTINGS ===")
aps = AboutPageSettings.objects.first()
if aps:
    for field in aps._meta.fields:
        val = getattr(aps, field.name)
        if val and ("31229" in str(val) or "३१२२९" in str(val)):
            print(f"AboutPageSettings {field.name}: {val}")
