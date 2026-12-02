import os
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.stdout.reconfigure(encoding='utf-8')

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connection
from django.db.models.signals import pre_save
from main.signals import auto_translate_fields

pre_save.disconnect(auto_translate_fields)

if connection.vendor == 'sqlite':
    try:
        with connection.cursor() as cursor:
            cursor.execute("PRAGMA busy_timeout = 60000;")
            cursor.execute("PRAGMA journal_mode = WAL;")
            cursor.execute("PRAGMA synchronous = NORMAL;")
    except Exception:
        pass

from main.models import PricingCategory, PricingItem

PRICING_DATA = [
    {
        "category_en": "OPD, Consultation & Diagnostics",
        "category_ne": "ओपीडी, परामर्श तथा परीक्षण",
        "items": [
            {
                "name_en": "Specialist Doctor OPD Fee",
                "name_ne": "विशेषज्ञ डाक्टर ओपीडी शुल्क",
                "price": "500",
            },
            {
                "name_en": "Dental Examination (OPD Checkup)",
                "name_ne": "दन्त परीक्षण (ओपीडी चेकअप)",
                "price": "300",
            },
            {
                "name_en": "Dental X-ray (IOPAR / RVG)",
                "name_ne": "दन्त एक्स-रे (IOPAR / RVG)",
                "price": "250",
            },
        ],
    },
    {
        "category_en": "Scaling & Tooth Fillings",
        "category_ne": "दाँत सफाइ र फिलिङ",
        "items": [
            {
                "name_en": "Teeth Cleaning (Scaling)",
                "name_ne": "दाँत सफाइ (स्केलिङ)",
                "price": "1,000 - 2,500",
            },
            {
                "name_en": "Simple Tooth Filling (GIC Cement)",
                "name_ne": "साधारण दाँत भर्ने (GIC सिमेन्ट)",
                "price": "800 - 1,500",
            },
            {
                "name_en": "Tooth-Colored Filling (Composite)",
                "name_ne": "दाँतको रङ जस्तै फिलिङ (कम्पोजिट)",
                "price": "1,500 - 2,000",
            },
            {
                "name_en": "Anterior Esthetic Restoration (Front Tooth Filling)",
                "name_ne": "अगाडिको दाँतको सौन्दर्य फिलिङ",
                "price": "3,000 - 5,000",
            },
        ],
    },
    {
        "category_en": "Root Canal Treatment (RCT)",
        "category_ne": "रूट क्यानल उपचार (RCT)",
        "items": [
            {
                "name_en": "Root Canal Treatment (RCT) - Anterior",
                "name_ne": "रूट क्यानल उपचार (RCT) - अगाडिको दाँत",
                "price": "4,000 - 5,000",
            },
            {
                "name_en": "Root Canal Treatment (RCT) - Posterior",
                "name_ne": "रूट क्यानल उपचार (RCT) - पछाडिको दाँत",
                "price": "5,000 - 7,000",
            },
            {
                "name_en": "Single-Sitting RCT",
                "name_ne": "एकै बसाइमा रूट क्यानल (Single-Sitting RCT)",
                "price": "7,000 - 10,000",
            },
        ],
    },
    {
        "category_en": "Dental Crowns & Dentures",
        "category_ne": "डेन्टल क्राउन र दाँत सेट (डेन्चर)",
        "items": [
            {
                "name_en": "Dental Crown - All Metal",
                "name_ne": "डेन्टल क्राउन - मेटल",
                "price": "4,000 per unit",
            },
            {
                "name_en": "Dental Crown - Metal Ceramic",
                "name_ne": "डेन्टल क्राउन - मेटल सेरामिक",
                "price": "5,000 per unit",
            },
            {
                "name_en": "Dental Crown - E-max",
                "name_ne": "डेन्टल क्राउन - इ-म्याक्स (E-max)",
                "price": "12,000",
            },
            {
                "name_en": "Dental Crown - Zirconia",
                "name_ne": "डेन्टल क्राउन - जिरकोनिया (Zirconia)",
                "price": "17,000 - 20,000",
            },
            {
                "name_en": "Removable Partial Denture (RPD)",
                "name_ne": "निकाल्न मिल्ने आंशिक दाँत सेट (RPD)",
                "price": "1,500 - 8,000",
            },
            {
                "name_en": "Complete Denture",
                "name_ne": "पूर्ण दाँत सेट (Complete Denture)",
                "price": "20,000 - 40,000",
            },
            {
                "name_en": "Cast Partial Denture",
                "name_ne": "कास्ट पार्सियल डेन्चर",
                "price": "10,000 - 15,000",
            },
        ],
    },
    {
        "category_en": "Orthodontics (Braces)",
        "category_ne": "अर्थोडोन्टिक्स (ब्रेसेस)",
        "items": [
            {
                "name_en": "Orthodontic Treatment (Removable Braces)",
                "name_ne": "अर्थोडोन्टिक उपचार (निकाल्न मिल्ने ब्रेसेस)",
                "price": "5,000 - 15,000",
            },
            {
                "name_en": "Orthodontic Treatment (Fixed Braces)",
                "name_ne": "अर्थोडोन्टिक उपचार (फिक्स्ड ब्रेसेस)",
                "price": "50,000 - 70,000",
            },
        ],
    },
    {
        "category_en": "Tooth Extraction & Oral Surgery",
        "category_ne": "दाँत निकाल्ने र मुख शल्यक्रिया",
        "items": [
            {
                "name_en": "Extraction of Primary (Child) Tooth",
                "name_ne": "बच्चाको दूधको दाँत निकाल्ने",
                "price": "300 - 500",
            },
            {
                "name_en": "Extraction of Anterior Tooth",
                "name_ne": "अगाडिको दाँत निकाल्ने",
                "price": "800 - 1,500",
            },
            {
                "name_en": "Wisdom Tooth Extraction",
                "name_ne": "अक्कल बंगारा निकाल्ने",
                "price": "2,500 - 5,000",
            },
            {
                "name_en": "Surgical Tooth Extraction",
                "name_ne": "दाँतको शल्यक्रिया गरी निकाल्ने",
                "price": "5,000 - 15,000",
            },
            {
                "name_en": "Tooth Extraction Under General Anesthesia",
                "name_ne": "जनरल एनेस्थेसियामा दाँत निकाल्ने",
                "price": "30,000 - 40,000",
            },
            {
                "name_en": "Oral Lesion / Ulcer Surgery",
                "name_ne": "मुखको घाउ / अल्सर शल्यक्रिया",
                "price": "3,000 - 6,000",
            },
            {
                "name_en": "Salivary Gland Duct Stone Removal",
                "name_ne": "र्‍याल ग्रन्थी नलीको पत्थरी निकाल्ने",
                "price": "8,000 - 15,000",
            },
        ],
    },
]


def safe_execute(func):
    for attempt in range(10):
        try:
            return func()
        except Exception as e:
            if 'locked' in str(e).lower() and attempt < 9:
                connection.close()
                time.sleep(1)
            else:
                raise e


def run():
    print("Clearing and re-populating pricing categories and items with English & Nepali translations...")
    safe_execute(lambda: PricingItem.objects.all().delete())
    safe_execute(lambda: PricingCategory.objects.all().delete())

    cat_order = 1
    item_order = 1

    for block in PRICING_DATA:
        cat = safe_execute(lambda b=block, co=cat_order: PricingCategory.objects.create(
            name=b["category_en"],
            name_en=b["category_en"],
            name_ne=b["category_ne"],
            order=co
        ))
        cat_order += 1
        print(f"[Category] {cat.name_en} -> {cat.name_ne}")

        for item_data in block["items"]:
            item = safe_execute(lambda c=cat, idata=item_data, io=item_order: PricingItem.objects.create(
                category=c,
                name=idata["name_en"],
                name_en=idata["name_en"],
                name_ne=idata["name_ne"],
                price=idata["price"],
                price_en=idata["price"],
                price_ne=idata["price"],
                order=io
            ))
            item_order += 1
            print(f"   [{item.order}] {item.name_en} -> {item.price}")

    print(f"\nPricing data populated successfully ({PricingItem.objects.count()} items)!")


if __name__ == '__main__':
    run()
