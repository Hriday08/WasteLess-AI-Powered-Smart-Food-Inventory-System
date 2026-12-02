from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import date
import os

from werkzeug.utils import secure_filename

from extensions import db
from models.inventory import InventoryItem
from models.expiry import ExpiryLog


inventory = Blueprint("inventory", __name__)


# -----------------------------
# Image Upload Configuration
# -----------------------------

UPLOAD_FOLDER = "static/uploads"

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# -----------------------------
# Inventory Page
# -----------------------------

@inventory.route("/inventory")
@login_required
def inventory_page():

    items = InventoryItem.query.filter_by(
        user_id=current_user.id
    ).all()

    today = date.today()

    for item in items:

        if item.expiry_date:

            days_remaining = (item.expiry_date - today).days

            if days_remaining < 0:
                status = "Expired"

            elif days_remaining <= 3:
                status = "Expiring Soon"

            else:
                status = "Safe"

            # Save current status in inventory table
            item.freshness_status = status

            # Save expiry check in expiry_logs table
            log = ExpiryLog(
                inventory_item_id=item.id,
                status=status,
                days_remaining=days_remaining
            )

            db.session.add(log)

    db.session.commit()

    return render_template(
        "inventory.html",
        items=items,
        today=today
    )


# -----------------------------
# Add Food Item
# -----------------------------

@inventory.route("/inventory/add", methods=["GET", "POST"])
@login_required
def add_item():

    if request.method == "POST":

        # -----------------------------
        # Handle Image Upload
        # -----------------------------

        image = request.files.get("image")

        image_path = None

        if image and image.filename:

            if allowed_file(image.filename):

                filename = secure_filename(image.filename)

                upload_folder = os.path.join(
                    os.getcwd(),
                    UPLOAD_FOLDER
                )

                os.makedirs(
                    upload_folder,
                    exist_ok=True
                )

                image.save(
                    os.path.join(
                        upload_folder,
                        filename
                    )
                )

                image_path = f"uploads/{filename}"

            else:

                flash(
                    "Only JPG, JPEG and PNG images are allowed."
                )

                return redirect(
                    url_for("inventory.add_item")
                )

        # -----------------------------
        # Get Form Data
        # -----------------------------

        item_name = request.form["item_name"]
        category = request.form["category"]
        quantity = request.form["quantity"]
        storage_type = request.form["storage_type"]
        purchase_date = request.form["purchase_date"]
        expiry_date = request.form["expiry_date"]

        # -----------------------------
        # Create Inventory Item
        # -----------------------------

        item = InventoryItem(
            user_id=current_user.id,
            item_name=item_name,
            category=category,
            quantity=quantity,
            storage_type=storage_type,
            purchase_date=purchase_date,
            expiry_date=expiry_date,
            image_path=image_path
        )

        db.session.add(item)

        db.session.commit()

        flash("Food item added successfully!")

        return redirect(
            url_for("inventory.inventory_page")
        )

    return render_template("add_item.html")


# -----------------------------
# Remove Food Item
# -----------------------------

@inventory.route("/inventory/delete/<int:item_id>", methods=["POST"])
@login_required
def delete_item(item_id):

    # Find the item belonging to the logged-in user
    item = InventoryItem.query.filter_by(
        id=item_id,
        user_id=current_user.id
    ).first_or_404()

    # Delete the item
    db.session.delete(item)

    # Save changes
    db.session.commit()

    flash("Food item removed from inventory.")

    return redirect(
        url_for("inventory.inventory_page")
    )