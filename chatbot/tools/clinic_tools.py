from typing import Dict, Any
from main.models import SiteSettings, Doctor

def get_clinic_information() -> Dict[str, Any]:
    """
    Returns verified Dhangadhi clinic location, hours, contact numbers, and details dynamically from the database.
    """
    settings = SiteSettings.objects.first()
    director = Doctor.objects.filter(is_active=True).first()

    primary_phone = settings.primary_phone if settings and settings.primary_phone else "091-591181"
    secondary_phone = settings.secondary_phone if settings and settings.secondary_phone else "981-2646607 / 984-8631371"
    whatsapp_number = settings.whatsapp_number if settings and settings.whatsapp_number else "9779812646607"
    clean_whatsapp = whatsapp_number.replace('+', '').replace('-', '').replace(' ', '')
    email = settings.email if settings and settings.email else "Info@nikodental.com.np"
    address = settings.address if settings and settings.address else "Campus Chowk, Campus Road, Dhangadhi 10900"
    landmark = settings.landmark if settings and settings.landmark else "Campus Chowk, Dhangadhi"
    hours = settings.working_hours_weekdays if settings and settings.working_hours_weekdays else "Monday to Sunday (Open 7 Days): 7:30 AM to 7:30 PM"

    director_str = f"Dr. {director.name} ({director.designation}, {director.qualifications}, NMC #{director.nmc_number})" if director else "Dental Specialist & Medical Team"

    return {
        'clinic_name': "Niko Dental and Health Care Dhangadi",
        'location': f"{address} ({landmark})",
        'city': "Campus Chowk, Campus Road, Dhangadhi 10900, Nepal",
        'primary_phone': primary_phone,
        'secondary_phone': secondary_phone,
        'whatsapp_number': whatsapp_number,
        'whatsapp_link': f"https://wa.me/{clean_whatsapp}",
        'email': email,
        'opening_hours': hours,
        'clinical_director': director_str,
        'amenities': [
            "Class-B Autoclave 100% Hospital-Grade Sterilization",
            "Digital Low-Radiation RVG X-Rays",
            "Painless Rotary Endodontics",
            "Comfortable modern operatory",
            "Convenient parking and central Dhangadhi location"
        ]
    }

