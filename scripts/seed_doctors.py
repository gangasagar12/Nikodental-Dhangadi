import os
import sys
import django

# Add root project path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from main.models import Doctor

def seed_doctors():
    print("Seeding Niko Dental Doctors & Specialists...")

    doctors_data = [
        {
            "name": "Niko Dental Specialist Team",
            "designation": "Clinical Director & Senior Dental Surgeon",
            "nmc_number": "32524",
            "experience_years": 6,
            "bio": "Niko Dental Specialist Team is the Clinical Director at Niko Dental and Health Care. Dedicated to ethical, patient-centric oral healthcare, he specializes in painless microscopic root canal therapy, aesthetic restorations, and comprehensive dental surgery with hospital-grade sterilization protocols.",
            "order": 1,
            "is_active": True,
        },
        {
            "name": "Bijaya Acharya",
            "designation": "Dental Surgeon & General Practitioner",
            "nmc_number": "40748",
            "experience_years": 2,
            "bio": "Dr. Bijaya Acharya focuses on patient comfort and comprehensive preventive dentistry, routine check-ups, aesthetic dental restorations, and gentle oral healthcare treatments.",
            "order": 2,
            "is_active": True,
        },
        {
            "name": "Sudeep Subedi",
            "designation": "Consultant Prosthodontist & Implantologist",
            "nmc_number": "13962",
            "experience_years": 4,
            "bio": "Dr. Sudeep Subedi is a Consultant Prosthodontist dedicated to restoring oral function, aesthetics, and confidence through advanced crowns, bridges, complete dentures, and dental implant prosthetics.",
            "order": 3,
            "is_active": True,
        },
        {
            "name": "Aarati Sharma",
            "designation": "Senior Orthodontic Consultant",
            "nmc_number": "24185",
            "experience_years": 8,
            "bio": "Dr. Aarati Sharma specializes in correcting crooked teeth, severe bite misalignments, and invisible smile transformations utilizing modern self-ligating ceramic braces and digital clear aligner systems.",
            "order": 4,
            "is_active": True,
        },
        {
            "name": "Pratik Adhikari",
            "designation": "Periodontist & Implant Surgeon",
            "nmc_number": "21950",
            "experience_years": 7,
            "bio": "Dr. Pratik Adhikari is an experienced periodontist and implantologist specializing in computer-guided titanium dental implants, sinus lift bone grafting, and advanced laser periodontal therapies.",
            "order": 5,
            "is_active": True,
        },
        {
            "name": "Sneha Shrestha",
            "designation": "Pediatric & Preventive Dental Surgeon",
            "nmc_number": "34812",
            "experience_years": 4,
            "bio": "Dr. Sneha Shrestha creates a fun, anxiety-free dental experience for children and teenagers. She focuses on pediatric preventive care, pit & fissure sealants, gentle fillings, and fluoride enamel therapies.",
            "order": 6,
            "is_active": True,
        }
    ]

    for d in doctors_data:
        doc, created = Doctor.objects.update_or_create(
            name=d["name"],
            defaults={
                "designation": d["designation"],
                "nmc_number": d["nmc_number"],
                "experience_years": d["experience_years"],
                "bio": d["bio"],
                "order": d["order"],
                "is_active": d["is_active"],
            }
        )
        status = "Created" if created else "Updated"
        print(f"  {status} Doctor: Dr. {doc.name} ({doc.designation})")

    print(f"Successfully seeded {Doctor.objects.count()} doctor profiles into the database!")

if __name__ == "__main__":
    seed_doctors()
