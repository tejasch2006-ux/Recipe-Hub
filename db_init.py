from app import app
from models import db, Recipe

sample = [
    {
        "title": "Masala Omelette",
        "description": "Simple spicy omelette with Indian masalas.",
        "ingredients": "2 eggs\n1 small onion\n1 green chili\nsalt\npepper\n1 tbsp oil",
        "steps": "Crack eggs and whisk\nChop onion and chili\nMix veggies to eggs\nHeat pan, add oil\nCook 2 min each side",
        "tags": "breakfast,eggs,quick"
    },
    {
        "title": "Peanut Butter Banana Toast",
        "description": "Healthy breakfast toast.",
        "ingredients": "2 slices bread\n2 tbsp peanut butter\n1 banana\nhoney (optional)",
        "steps": "Toast bread\nSpread peanut butter\nSlice banana on top\nDrizzle honey",
        "tags": "breakfast,healthy,quick"
    }
]

with app.app_context():
    db.create_all()
    for r in sample:
        if not Recipe.query.filter_by(title=r["title"]).first():
            recipe = Recipe(**r)
            db.session.add(recipe)
    db.session.commit()
    print("Database initialized with sample recipes.")
