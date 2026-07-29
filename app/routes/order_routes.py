# Di dalam app/routes/order_routes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models.order import Order # Pastikan import ini sesuai dengan file models Anda

order_bp = Blueprint('order_bp', __name__)

# READ: Tampilkan Dashboard Pesanan
@order_bp.route('/admin/orders', methods=['GET'])
def admin_orders():
    # Menampilkan pesanan terbaru di atas
    orders = Order.query.order_by(Order.id.desc()).all()
    return render_template('admin_orders.html', orders=orders)

# UPDATE: Ubah Status Pesanan (Menunggu -> Diproses -> Selesai / Batal)
@order_bp.route('/api/admin/update-order-status/<int:id>', methods=['POST'])
def update_order_status(id):
    order = Order.query.get_or_404(id)
    status_baru = request.form.get('status') # Ambil status dari dropdown HTML
    
    if status_baru in ['Menunggu', 'Diproses', 'Selesai', 'Batal']:
        order.status = status_baru
        db.session.commit()
        flash(f'Status pesanan #{id} berhasil diubah menjadi {status_baru}.', 'success')
        
    return redirect(url_for('order_bp.admin_orders'))

# DELETE: Hapus Data Pesanan (Opsional, biasanya pesanan hanya dibatalkan, bukan dihapus permanen)
@order_bp.route('/api/admin/delete-order/<int:id>', methods=['POST'])
def delete_order(id):
    order = Order.query.get_or_404(id)
    db.session.delete(order)
    db.session.commit()
    flash('Data pesanan berhasil dihapus.', 'success')
    return redirect(url_for('order_bp.admin_orders'))