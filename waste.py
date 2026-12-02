from extensions import db


class WasteLog(db.Model):
    __tablename__ = "waste_logs"

    id = db.Column(db.Integer, primary_key=True)

    inventory_item_id = db.Column(
        db.Integer,
        db.ForeignKey("inventory_items.id", ondelete="CASCADE"),
        nullable=False
    )

    quantity = db.Column(db.Integer, nullable=False)
    reason = db.Column(db.String(255))

    wasted_at = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )