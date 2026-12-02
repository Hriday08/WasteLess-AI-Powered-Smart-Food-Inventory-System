from extensions import db


class ExpiryLog(db.Model):
    __tablename__ = "expiry_logs"

    id = db.Column(db.Integer, primary_key=True)

    inventory_item_id = db.Column(
        db.Integer,
        db.ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False
    )

    status = db.Column(db.String(50), nullable=False)
    days_remaining = db.Column(db.Integer)

    checked_at = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )