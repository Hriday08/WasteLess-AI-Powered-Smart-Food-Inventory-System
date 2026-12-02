from flask import Blueprint, render_template
from flask_login import login_required, current_user
from datetime import date
from models.inventory import InventoryItem
from models.waste import WasteLog

analytics = Blueprint("analytics", __name__)

@analytics.route("/analytics")
@login_required
def analytics_page():
    items = InventoryItem.query.filter_by(user_id=current_user.id).all()
    today = date.today()
    total_items = len(items)
    safe_items = expiring_items = expired_items = 0
    category_counts = {}
    storage_counts = {}
    for item in items:
        category = item.category or "Other"
        category_counts[category] = category_counts.get(category, 0) + 1
        storage = item.storage_type or "Other"
        storage_counts[storage] = storage_counts.get(storage, 0) + 1
        if item.expiry_date:
            days = (item.expiry_date - today).days
            if days < 0: expired_items += 1
            elif days <= 3: expiring_items += 1
            else: safe_items += 1
    waste_logs = (WasteLog.query.join(InventoryItem, WasteLog.inventory_item_id == InventoryItem.id)
                  .filter(InventoryItem.user_id == current_user.id).all())
    total_wasted_quantity = sum(log.quantity for log in waste_logs)
    waste_reasons = {}
    for log in waste_logs:
        reason = log.reason or "Other"
        waste_reasons[reason] = waste_reasons.get(reason, 0) + log.quantity
    return render_template("analytics.html", total_items=total_items, safe_items=safe_items,
        expiring_items=expiring_items, expired_items=expired_items, category_counts=category_counts,
        storage_counts=storage_counts, waste_reasons=waste_reasons,
        total_wasted_quantity=total_wasted_quantity,
        max_category=max(category_counts.values(), default=1),
        max_storage=max(storage_counts.values(), default=1),
        max_reason=max(waste_reasons.values(), default=1))
