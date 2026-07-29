from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app import db # Pastikan import ini sesuai dengan inisialisasi db di app.py atau __init__.py Anda

class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_name = db.Column(db.String, nullable=False)
    whatsapp = db.Column(db.String, nullable=False)
    address = db.Column(db.Text, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    order_items = db.Column(JSONB, nullable=False) # Menyimpan list keranjang
    total_price = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String, nullable=False)
    status = db.Column(db.String, default='Menunggu', nullable=False) # Menunggu, Diproses, Selesai, Batal
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            'id': str(self.id),
            'customer_name': self.customer_name,
            'whatsapp': self.whatsapp,
            'address': self.address,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'order_items': self.order_items,
            'total_price': self.total_price,
            'payment_method': self.payment_method,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }