from app.models.order import Order
from app import db

def create_new_order(data):
    try:
        new_order = Order(
            customer_name=data.get('customer_name'),
            whatsapp=data.get('whatsapp'),
            address=data.get('address'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            order_items=data.get('order_items'),
            total_price=data.get('total_price'),
            payment_method=data.get('payment_method'),
            status='Menunggu'
        )
        db.session.add(new_order)
        db.session.commit()
        return {"success": True, "message": "Pesanan berhasil dibuat", "data": new_order.to_dict()}, 201
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": f"Terjadi kesalahan: {str(e)}"}, 500

def get_all_orders():
    # Mengambil semua pesanan, diurutkan dari yang terbaru
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return [order.to_dict() for order in orders]

def update_order_status(order_id, new_status):
    try:
        order = Order.query.get(order_id)
        if not order:
            return {"success": False, "message": "Pesanan tidak ditemukan"}, 404
        
        order.status = new_status
        db.session.commit()
        return {"success": True, "message": "Status berhasil diupdate", "data": order.to_dict()}, 200
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": f"Terjadi kesalahan: {str(e)}"}, 500