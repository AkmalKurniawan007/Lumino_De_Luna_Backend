from flask import Blueprint, render_template, request, redirect, url_for, flash,jsonify
from app import db
from app.models.menu import Menu

menu_bp = Blueprint('menu_bp', __name__)
@menu_bp.route('/api/menus', methods=['GET'])
def get_menus():
    # Ambil semua menu dari database (asumsi menggunakan SQLAlchemy)
    menus = Menu.query.all()
    
    # Format data menjadi List of Dictionary
    menu_list = []
    for menu in menus:
        menu_list.append({
            "id": menu.id,
            "name": menu.name,
            "category": menu.category,
            "price": menu.price,
            "image_url": menu.image_url
            # Sesuaikan nama variabel di atas dengan kolom di database Anda
        })
    
    # Bungkus dalam key "data" karena HomeController di Flutter mengekstrak jsonResponse['data']
    return jsonify({"data": menu_list}), 200

# Menggabungkan Form Tambah & Daftar Menu di satu halaman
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
    
    # Ambil semua menu dari database, urutkan dari yang terbaru
    menus = Menu.query.order_by(Menu.created_at.desc()).all()
    
    # Kirim data 'menus' ke template HTML
    return render_template('add_menu.html', menus=menus)

# Rute Baru: Toggle Sembunyikan/Tampilkan Menu
@menu_bp.route('/api/admin/toggle-menu/<uuid:id>', methods=['POST'])
def toggle_menu(id):
    menu = Menu.query.get_or_404(id)
    # Balikkan statusnya (True jadi False, False jadi True)
    menu.is_available = not menu.is_available 
    db.session.commit()
    
    status = "ditampilkan" if menu.is_available else "disembunyikan"
    flash(f'Menu {menu.name} berhasil {status}.', 'success')
    return redirect(url_for('menu_bp.add_menu'))

# Rute Hapus Menu
@menu_bp.route('/api/admin/delete-menu/<uuid:id>', methods=['POST'])
def delete_menu(id):
    menu = Menu.query.get_or_404(id)
    db.session.delete(menu)
    db.session.commit()
    flash(f'Menu {menu.name} berhasil dihapus.', 'success')
    return redirect(url_for('menu_bp.add_menu'))

@menu_bp.route('/dashboard', methods=['GET']) # Sesuaikan @blueprint-nya jika berbeda
def dashboard():
    return render_template('dashboard.html')

@menu_bp.route('/edit-menu/<id>', methods=['GET', 'POST'])
def edit_menu(id):
    # Cari menu berdasarkan ID
    menu = Menu.query.get_or_404(id)

    if request.method == 'POST':
        # Ambil data baru dari form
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

    # Jika method GET, tampilkan halaman edit_menu.html beserta data lama
    return render_template('edit_menu.html', menu=menu)

@menu_bp.route('/orders', methods=['GET'])
def orders():
    # Untuk sementara kita render tampilannya dulu.
    # Nanti kita akan ambil data pesanan asli dari Supabase di sini.
    return render_template('order.html')