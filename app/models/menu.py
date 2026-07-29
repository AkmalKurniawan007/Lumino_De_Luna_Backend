from app import db
from sqlalchemy.dialects.postgresql import UUID # Import khusus untuk UUID PostgreSQL[cite: 1]
import uuid #[cite: 1]

class Menu(db.Model): #[cite: 1]
    __tablename__ = 'menus' #[cite: 1]

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4) #[cite: 1]
    name = db.Column(db.Text, nullable=False) #[cite: 1]
    description = db.Column(db.Text, nullable=True) #[cite: 1]
    price = db.Column(db.Numeric, nullable=False) #[cite: 1]
    category = db.Column(db.Text, nullable=True) #[cite: 1]
    image_url = db.Column(db.Text, nullable=True) #[cite: 1]
    created_at = db.Column(db.DateTime, server_default=db.func.now()) #[cite: 1]
    
    # TAMBAHKAN BARIS INI: Untuk fitur sembunyikan menu / stok kosong
    is_available = db.Column(db.Boolean, default=True)

    def to_dict(self): #[cite: 1]
        return { #[cite: 1]
            'id': str(self.id) if self.id else None, #[cite: 1]
            'name': self.name, #[cite: 1]
            'description': self.description, #[cite: 1]
            'price': float(self.price) if self.price is not None else 0.0, #[cite: 1]
            'category': self.category, #[cite: 1]
            'image_url': self.image_url, #[cite: 1]
            'created_at': self.created_at.isoformat() if self.created_at else None, #[cite: 1]
            'is_available': self.is_available # Tambahkan juga di sini
        }