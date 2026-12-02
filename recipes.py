from flask import Blueprint, render_template
from flask_login import login_required, current_user
from datetime import date

from models.inventory import InventoryItem
from models.recipe import Recipe


recipes = Blueprint("recipes", __name__)


@recipes.route("/recipes")
@login_required
def recipes_page():

    # Get current user's inventory
    items = InventoryItem.query.filter_by(
        user_id=current_user.id
    ).all()

    today = date.today()

    # -------------------------------------------------
    # Create a set of ingredients available in inventory
    # -------------------------------------------------

    inventory_names = set()

    for item in items:
        if item.item_name:
            inventory_names.add(item.item_name.strip().lower())

    # -------------------------------------------------
    # Find recipes that match inventory
    # -------------------------------------------------

    all_recipes = Recipe.query.all()

    recipe_cards = []

    for recipe in all_recipes:

        ingredients_text = recipe.ingredients or ""

        ingredients = [
            ingredient.strip().lower()
            for ingredient in ingredients_text.split(",")
            if ingredient.strip()
        ]

        if not ingredients:
            continue

        matched_items = []
        missing_items = []

        # Check each recipe ingredient
        for ingredient in ingredients:

            if ingredient in inventory_names:
                matched_items.append(ingredient)
            else:
                missing_items.append(ingredient)

        # -------------------------------------------------
        # IMPORTANT:
        # Only show recipes where at least one ingredient
        # is available in the user's inventory.
        # -------------------------------------------------

        if len(matched_items) == 0:
            continue

        # -------------------------------------------------
        # Check whether matched ingredients are expiring soon
        # -------------------------------------------------

        priority_match = False
        priority_items = []

        for item in items:

            if not item.expiry_date:
                continue

            days_remaining = (
                item.expiry_date - today
            ).days

            if days_remaining <= 3 and days_remaining >= 0:

                item_name = item.item_name.strip().lower()

                if item_name in matched_items:
                    priority_match = True
                    priority_items.append(item.item_name)

        # -------------------------------------------------
        # Calculate recipe match percentage
        # -------------------------------------------------

        match_percentage = int(
            (len(matched_items) / len(ingredients)) * 100
        )

        recipe_cards.append({
            "recipe": recipe,
            "matched_items": matched_items,
            "missing_items": missing_items,
            "match_percentage": match_percentage,
            "priority_match": priority_match,
            "priority_items": priority_items
        })

    # -------------------------------------------------
    # Sort recipes
    #
    # 1. Recipes using food that expires soon
    # 2. Higher ingredient match
    # 3. More ingredients available
    # -------------------------------------------------

    recipe_cards.sort(
        key=lambda x: (
            not x["priority_match"],
            -x["match_percentage"],
            -len(x["matched_items"])
        )
    )

    return render_template(
        "recipes.html",
        recipes=recipe_cards
    )