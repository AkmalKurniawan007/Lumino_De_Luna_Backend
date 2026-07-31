from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models.menu import Menu
from app.models.order import Order
from datetime import date
from sqlalchemy import func
from collections import Counter

menu_bp = Blueprint('menu_bp', __name__)

@menu_bp.route('/api/menus', methods=['GET'])
def get_menus():
    menus = Menu.query.all()
    menu_list = []
    for menu in menus:
        menu_list.append({
            "id": menu.id,
            "name": menu.name,
            "category": menu.category,
            "price": menu.price,
            "image_url": menu.image_url
        })
    return jsonify({"data": menu_list}), 200

@menu_bp.route('/api/admin/add-menu', methods=['GET', 'POST'])
def add_menu():
    if request.method == 'POST':
        name = request.form.get('name')
        price = request.form.get('price')
        category = request.form.get('category')
        description = request.form.get('description')
        image_url = request.form.get('image_url')
        
        menu_baru = Menu(
            name=name, price=price, category=category,
            description=description, image_url=image_url
        )
        db.session.add(menu_baru)
        db.session.commit()
        
        flash('Menu berhasil ditambahkan!', 'success')
        return redirect(url_for('menu_bp.add_menu'))
    
    menus = Menu.query.order_by(Menu.created_at.desc()).all()
    return render_template('add_menu.html', menus=menus)

@menu_bp.route('/api/admin/toggle-menu/<uuid:id>', methods=['POST'])
def toggle_menu(id):
    menu = Menu.query.get_or_404(id)
    menu.is_available = not menu.is_available 
    db.session.commit()
    status = "ditampilkan" if menu.is_available else "disembunyikan"
    flash(f'Menu {menu.name} berhasil {status}.', 'success')
    return redirect(url_for('menu_bp.add_menu'))

@menu_bp.route('/api/admin/delete-menu/<uuid:id>', methods=['POST'])
def delete_menu(id):
    menu = Menu.query.get_or_404(id)
    db.session.delete(menu)
    db.session.commit()
    flash(f'Menu {menu.name} berhasil dihapus.', 'success')
    return redirect(url_for('menu_bp.add_menu'))

@menu_bp.route('/edit-menu/<id>', methods=['GET', 'POST'])
def edit_menu(id):
    menu = Menu.query.get_or_404(id)
    if request.method == 'POST':
        menu.name = request.form.get('name')
        menu.category = request.form.get('category')
        menu.price = float(request.form.get('price'))
        menu.image_url = request.form.get('image_url')
        menu.description = request.form.get('description')
        try:
            db.session.commit()
            flash('Menu berhasil diperbarui!', 'success')
            return redirect(url_for('menu_bp.add_menu'))
        except Exception as e:
            db.session.rollback()
            flash(f'Gagal memperbarui menu: {str(e)}', 'error')

    return render_template('edit_menu.html', menu=menu)

@menu_bp.route('/dashboard', methods=['GET'])
def dashboard():
    today = date.today()
    current_month = today.month
    current_year = today.year

    # 1. Total Pesanan Hari Ini
    total_orders_today = db.session.query(Order).filter(db.cast(Order.created_at, db.Date) == today).count()

    # 2. Pendapatan Bulan Ini (Selain yang dibatalkan)
    monthly_revenue = db.session.query(func.sum(Order.total_price)).filter(
        func.extract('month', Order.created_at) == current_month,
        func.extract('year', Order.created_at) == current_year,
        Order.status != 'Dibatalkan'
    ).scalar() or 0

    # 3. Total Menu Aktif
    total_menus = Menu.query.filter_by(is_available=True).count()

    # 4. Ambil 5 Pesanan Terbaru
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()

    # 5. Algoritma Pencarian Menu Paling Laris (Mengambil dari keranjang JSON)
    successful_orders = Order.query.filter(Order.status.in_(['Pesanan Diproses', 'Sedang Dikirim', 'Selesai'])).all()
    menu_counter = Counter()
    
    for order in successful_orders:
        if order.order_items:
            for item in order.order_items:
                # Menggunakan method get dari dictionary untuk keamanan
                menu_counter[item.get('name', 'Menu Tidak Dikenal')] += 1
                
    # Ambil 2 menu terlaris untuk dicocokkan dengan desain UI
    top_menus = menu_counter.most_common(2)

    return render_template(
        'dashboard.html', 
        total_orders_today=total_orders_today,
        monthly_revenue=monthly_revenue,
        total_menus=total_menus,
        recent_orders=recent_orders,
        top_menus=top_menus
    )