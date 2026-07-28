from app.database.database import SessionLocal
from app.models.fertilizer import Fertilizer


def seed_fertilizers():
    db = SessionLocal()

    fertilizers = [
        {
            "fertilizer_name": "Urea",
            "nitrogen": 46,
            "phosphorus": 0,
            "potassium": 0,
            "description": "High nitrogen fertilizer for vegetative growth.",
            "application_method": "Broadcast or side dressing."
        },
        {
            "fertilizer_name": "DAP",
            "nitrogen": 18,
            "phosphorus": 46,
            "potassium": 0,
            "description": "Provides nitrogen and phosphorus.",
            "application_method": "Apply during sowing."
        },
        {
            "fertilizer_name": "MOP",
            "nitrogen": 0,
            "phosphorus": 0,
            "potassium": 60,
            "description": "Rich source of potassium.",
            "application_method": "Apply before flowering."
        },
        {
            "fertilizer_name": "NPK 19-19-19",
            "nitrogen": 19,
            "phosphorus": 19,
            "potassium": 19,
            "description": "Balanced fertilizer for all growth stages.",
            "application_method": "Foliar spray or soil application."
        },
        {
            "fertilizer_name": "Compost",
            "nitrogen": 5,
            "phosphorus": 3,
            "potassium": 2,
            "description": "Organic fertilizer improving soil fertility.",
            "application_method": "Mix into soil before planting."
        },
        {
            "fertilizer_name": "Vermicompost",
            "nitrogen": 3,
            "phosphorus": 2,
            "potassium": 2,
            "description": "Organic fertilizer produced by earthworms.",
            "application_method": "Mix into topsoil."
        },
        {
            "fertilizer_name": "SSP",
            "nitrogen": 0,
            "phosphorus": 16,
            "potassium": 0,
            "description": "Single Super Phosphate for phosphorus deficiency.",
            "application_method": "Apply at planting."
        },
        {
            "fertilizer_name": "Ammonium Sulphate",
            "nitrogen": 21,
            "phosphorus": 0,
            "potassium": 0,
            "description": "Nitrogen fertilizer containing sulfur.",
            "application_method": "Broadcast before irrigation."
        },
        {
            "fertilizer_name": "Potassium Sulphate",
            "nitrogen": 0,
            "phosphorus": 0,
            "potassium": 50,
            "description": "Potassium fertilizer for fruit quality.",
            "application_method": "Apply near root zone."
        },
        {
            "fertilizer_name": "Organic Manure",
            "nitrogen": 2,
            "phosphorus": 1,
            "potassium": 2,
            "description": "Improves soil structure and microbial activity.",
            "application_method": "Mix with soil before sowing."
        },
    ]

    for fertilizer in fertilizers:
        exists = (
            db.query(Fertilizer)
            .filter(
                Fertilizer.fertilizer_name == fertilizer["fertilizer_name"]
            )
            .first()
        )

        if not exists:
            db.add(Fertilizer(**fertilizer))
            print(f"Inserted {fertilizer['fertilizer_name']}")

    db.commit()
    db.close()

    print("Fertilizer data seeded successfully.")


if __name__ == "__main__":
    seed_fertilizers()