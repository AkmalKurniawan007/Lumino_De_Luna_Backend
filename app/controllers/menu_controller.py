from flask import jsonify, render_template, request, redirect, url_for, flash
from app.models.menu import Menu
from app import db # Diperlukan untuk menyimpan data ke database

# --- FUNGSI LAMA UNTUK FLUTTER ---
def get_all_menus():
    try:
        menus = Menu.query.all()
        menu_list = [menu.to_dict() for menu in menus]
        return jsonify({"status": "success", "data": menu_list}), 200
    except Exception as e:
        print(f"============= ERROR GET MENUS: {str(e)} =============")
        return jsonify({"status": "error", "message": str(e)}), 500

# --- FUNGSI BARU UNTUK WEB ADMIN ---
def add_menu_web():
    if request.method == 'POST':
        try:
            name = request.form.get('name')
            description = request.form.get('description')
            price = request.form.get('price')
            category = request.form.get('category')
            image_url = request.form.get('image_url')

            new_menu = Menu(
                name=name,
                description=description,
                price=price,
                category=category,
                image_url=image_url
            )
            db.session.add(new_menu)
            db.session.commit()
            
            flash('Menu berhasil ditambahkan ke database!', 'success')
            return redirect(url_for('menu_bp.add_menu_web'))
            
        except Exception as e:
            flash(f'Terjadi kesalahan: {str(e)}', 'danger')
            return redirect(url_for('menu_bp.add_menu_web'))

    return render_template('add_menu.html')