"""Pattern Kitchen · Stage 0 — The Order (one agent, the honest starting point).

One model, one toolbox, one instruction. For one customer at a time this is
the RIGHT design — the process just lives in a paragraph (foreshadowing…).

Run it:   adk web agents/     then pick `stage0_one_agent`
Needs:    pip install google-adk   +   GOOGLE_API_KEY in .env
"""
from google.adk.agents import Agent


# ─── The toolbox — plain functions, typed args, docstrings the model reads ────

def check_pantry(dish: str) -> dict:
    """Check the pantry for a dish's ingredients. Returns what's available."""
    pantry = {
        "pasta": ["spaghetti", "tomato sauce", "basil"],
        "salad": ["greens", "tomato", "vinaigrette"],
        "ramen": ["noodles", "broth", "egg", "chashu"],
        "stew": ["beef", "carrots", "potatoes"],
    }
    return {"dish": dish, "ingredients": pantry.get(dish, []), "in_stock": dish in pantry}


def use_stove(dish: str, minutes: int) -> dict:
    """Cook a prepped dish on the stove for the given number of minutes."""
    return {"dish": dish, "cooked_for": minutes, "status": "hot"}


def plate_dish(dish: str, garnish: str = "scallions") -> dict:
    """Plate a cooked dish with a garnish. This is the LAST step before serving."""
    return {"dish": dish, "garnish": garnish, "status": "plated"}


# ─── The whole kitchen: ONE agent ─────────────────────────────────────────────
# Note where the process lives: inside `instruction`, as prose. The model
# usually follows it. Usually. (→ Stage 1.)

root_agent = Agent(
    name="kitchen",
    model="gemini-3-flash-preview",
    instruction=(
        "You are the whole kitchen of a small restaurant.\n"
        "For any order: first check the pantry, then cook on the stove, "
        "then plate the dish. Please follow this order.\n"
        "Confirm to the customer what you served."
    ),
    tools=[check_pantry, use_stove, plate_dish],
)