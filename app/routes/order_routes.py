# Di dalam app/routes/order_routes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models.order import Order
import uuid 

order_bp = Blueprint('order_bp', __name__)

# READ: Tampilkan Dashboard Pesanan
@order_bp.route('/admin/orders', methods=['GET'])
def admin_orders():
    # Menampilkan pesanan terbaru di atas
    orders = Order.query.order_by(Order.created_at.desc()).all()
    # PASTIKAN MENGARAH KE order.html (Desain Baru)
    return render_template('order.html', orders=orders)

@order_bp.route('/api/admin/update-order-status/<string:id>', methods=['POST'])
def update_order_status(id):
    # Menggunakan uuid.UUID untuk mencari data yang tepat
    order = Order.query.get_or_404(uuid.UUID(id))
    status_baru = request.form.get('status')
    
    status_diizinkan = ['Menunggu Konfirmasi', 'Pesanan Diproses', 'Sedang Dikirim', 'Selesai', 'Dibatalkan']
    
    if status_baru in status_diizinkan:
        order.status = status_baru
        db.session.commit()
        flash(f'Status pesanan berhasil diubah menjadi {status_baru}.', 'success')
    else:
        flash(f'Status tidak valid.', 'error')
        
    return redirect(url_for('order_bp.admin_orders'))

@order_bp.route('/api/admin/delete-order/<string:id>', methods=['POST'])
def delete_order(id):
    order = Order.query.get_or_404(uuid.UUID(id))
    order.status = 'Dibatalkan'
    db.session.commit()
    flash('Pesanan berhasil dibatalkan (data tetap tersimpan di riwayat).', 'success')
    return redirect(url_for('order_bp.admin_orders'))

@order_bp.route('/api/orders', methods=['POST'])
def create_order():
    try:
        data = request.get_json()
        new_order = Order(
            customer_name=data.get('customer_name'),
            whatsapp=data.get('phone'),
            address=data.get('address'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            order_items=data.get('items'),
            payment_method=data.get('payment_method'),
            total_price=data.get('total_price'),
            status="Menunggu Konfirmasi"
        )
        db.session.add(new_order)
        db.session.commit()

        return jsonify({
            "message": "Pesanan berhasil dibuat",
            "order_id": str(new_order.id)
        }), 201

    except Exception as e:
        print("ERROR SAAT SIMPAN PESANAN:", str(e))
        return jsonify({"error": str(e)}), 500

@order_bp.route('/api/orders/<string:order_id>', methods=['GET'])
def get_order_status(order_id):
    try:
        order = Order.query.get(uuid.UUID(order_id))
        if not order:
            return jsonify({"error": "Pesanan tidak ditemukan"}), 404

        return jsonify({
            "data": {
                "order_id": str(order.id),
                "status": order.status
            }
        }), 200

    except Exception as e:
        print("ERROR CEK STATUS:", str(e))
        return jsonify({"error": str(e)}), 500