import os
from dotenv import load_dotenv

# Memuat variabel dari file .env
load_dotenv()

class Config:
    # 1. Konfigurasi SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv('SQLALCHEMY_DATABASE_URI')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # ==========================================
    # TAMBAHKAN PENGATURAN KONEKSI INI
    # ==========================================
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,  # Cek denyut nadi koneksi ke Supabase
        "pool_recycle": 300,    # Refresh koneksi setiap 5 menit
    }
    # ==========================================

    SECRET_KEY = 'kunci_rahasia_lumino_123'
    
    # 2. Konfigurasi Supabase Client (Untuk Auth & Gambar)
    SUPABASE_URL = os.getenv('SUPABASE_URL')
    SUPABASE_ANON_KEY = os.getenv('SUPABASE_ANON_KEY')