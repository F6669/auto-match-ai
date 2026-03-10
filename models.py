import sqlite3
from flask import g

DATABASE = 'database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

def close_db(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db(app):
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # جدول السيارات
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                make TEXT NOT NULL,
                model TEXT NOT NULL,
                year INTEGER,
                price REAL,
                fuel_efficiency REAL,
                safety_rating INTEGER,
                seats INTEGER,
                car_type TEXT,
                maintenance_cost REAL,
                spare_parts_cost REAL,
                promotion TEXT,
                image_url TEXT
            )
        ''')
        
        # جدول المستخدمين
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phone TEXT UNIQUE NOT NULL,
                verified INTEGER DEFAULT 0,
                name TEXT,
                age INTEGER,
                gender TEXT,
                country TEXT,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # إدراج بيانات السيارات الأولية إذا كان الجدول فارغاً
        cursor.execute("SELECT COUNT(*) FROM cars")
        if cursor.fetchone()[0] == 0:
            cars_data = [
                # هيونداي 2026
                ('Hyundai', 'Elantra GL Plus', 2026, 82000, 18.1, 5, 5, 'سيدان', 1100, 2800, 'ضمان ممتد 5 سنوات + صيانة مجانية لأول 20,000 كم', '/static/hyundai-elantra.jpg'),
                ('Hyundai', 'Sonata', 2026, 105000, 16.5, 5, 5, 'سيدان', 1400, 3200, 'خصم 10% على التأمين الشامل + شاشة ملاحة مجانية', '/static/hyundai-sonata.jpg'),
                ('Hyundai', 'Tucson', 2026, 115000, 15.2, 5, 5, 'SUV', 1500, 3600, 'عرض نقدي 7000 ريال + باقة صيانة لمدة 3 سنوات', '/static/hyundai-tucson.jpg'),
                ('Hyundai', 'Santa Fe', 2026, 150000, 14.0, 5, 7, 'SUV', 1900, 4200, 'ضمان 7 سنوات + خدمة مساعدة طريق مجانية', '/static/hyundai-santafe.jpg'),
                ('Hyundai', 'Kona', 2026, 95000, 17.5, 5, 5, 'SUV', 1300, 3000, 'تقسيط بدون فوائد لمدة 24 شهر', '/static/hyundai-kona.jpg'),
                ('Hyundai', 'Santa Cruz', 2026, 125000, 13.8, 5, 5, 'بيك أب', 1800, 4000, 'عرض خاص لأول 50 عميل', '/static/hyundai-santacruz.jpg'),
                
                # جيلي 2026
                ('Geely', 'Emgrand', 2026, 70000, 16.7, 5, 5, 'سيدان', 1050, 2500, 'عرض ولاء + صيانة مجانية لمدة سنة أو 20,000 كم', '/static/emgrand26.jpg'),
                ('Geely', 'Preface', 2026, 91655, 14.7, 5, 5, 'سيدان', 1200, 2800, 'شاشة 13.2 بوصة + كاميرا 540 درجة', '/static/geely-preface.jpg'),
                ('Geely', 'Cityray', 2026, 96485, 15.0, 5, 5, 'SUV', 1250, 2900, 'إضاءة داخلية 72 لون + جنوط رياضية', '/static/geely-cityray.jpg'),
                ('Geely', 'Coolray', 2026, 72335, 16.0, 5, 5, 'SUV', 1150, 2700, 'ركن آلي أوتوماتيكي + كاميرا 360°', '/static/geely-coolray.jpg'),
                ('Geely', 'Starray', 2026, 91425, 14.5, 5, 5, 'SUV', 1300, 3000, 'مساحات حساسة للمطر + مقاعد جلدية', '/static/geely-starray.jpg'),
                ('Geely', 'Okavango', 2026, 95450, 13.2, 5, 7, 'SUV', 1600, 3800, 'مثبت سرعة + كاميرا خلفية 360°', '/static/geely-okavango.jpg'),
                ('Geely', 'Tugella', 2026, 103385, 12.5, 5, 5, 'SUV', 1500, 3500, 'دفع رباعي + جنوط 20 بوصة + نظام صوت فاخر', '/static/geely-tugella.jpg'),
                
                # جينسيس 2026
                ('Genesis', 'GV70 2.5T', 2026, 180000, 13.5, 5, 5, 'SUV', 2000, 5000, 'شاشة 27 بوصة + نظام صوت متطور', '/static/genesis-gv70.jpg'),
                ('Genesis', 'GV70 2.5T Select', 2026, 191000, 13.5, 5, 5, 'SUV', 2100, 5200, 'مقاعد جلد فاخر + فتحة سقف بانورامية', '/static/genesis-gv70-select.jpg'),
                ('Genesis', 'GV70 2.5T Sport Advanced', 2026, 208000, 13.2, 5, 5, 'SUV', 2200, 5500, 'جنوط رياضية + نظام تعليق متكيف', '/static/genesis-gv70-sport.jpg'),
                ('Genesis', 'GV70 2.5T Sport Prestige', 2026, 220000, 13.0, 5, 5, 'SUV', 2300, 5800, 'جميع الكماليات + نظام صوت Lexicon', '/static/genesis-gv70-prestige.jpg'),
                ('Genesis', 'GV70 3.5T Sport Advanced', 2026, 238000, 11.5, 5, 5, 'SUV', 2500, 6200, 'محرك V6 تيربو + عادم رياضي', '/static/genesis-gv70-35t.jpg'),
                ('Genesis', 'GV70 3.5T Sport Prestige', 2026, 263000, 11.2, 5, 5, 'SUV', 2700, 6800, 'أعلى فئة + جميع التجهيزات', '/static/genesis-gv70-35t-prestige.jpg'),
                
                # زيكر 2026
                ('Zeekr', '001 Standard RWD', 2026, 230000, 0, 5, 5, 'هاتشباك', 800, 2000, 'كهربائية بالكامل - مدى 620 كم + شاحن منزلي مجاني', '/static/zeekr-001.jpg'),
                ('Zeekr', '001 Premium AWD', 2026, 255000, 0, 5, 5, 'هاتشباك', 850, 2200, 'دفع رباعي + مدى 590 كم + شاشات خلفية', '/static/zeekr-001-premium.jpg'),
                ('Zeekr', '001 Flagship AWD', 2026, 280000, 0, 5, 5, 'هاتشباك', 900, 2500, '544 حصان + تعليق هوائي + 0-100 في 3.8 ثانية', '/static/zeekr-001-flagship.jpg'),
                ('Zeekr', 'X', 2026, 175000, 0, 4, 5, 'SUV', 700, 1800, 'سيارة كهربائية صغيرة - مدى 440 كم', '/static/zeekr-x.jpg'),
                ('Zeekr', '7X', 2026, 195000, 0, 5, 5, 'SUV', 750, 1900, 'SUV كهربائية عائلية - مدى 550 كم', '/static/zeekr-7x.jpg'),
                
                # لوتس 2026
                ('Lotus', 'Emira I4 Turbo', 2026, 477000, 12.5, 5, 2, 'كوبيه', 3500, 12000, 'محرك AMG 400 حصان + تصميم مستوحى من الفورمولا 1', '/static/lotus-emira-i4.jpg'),
                ('Lotus', 'Emira V6 Supercharge', 2026, 530000, 11.8, 5, 2, 'كوبيه', 3800, 13000, 'محرك تويوتا V6 سوبرتشارجر + قير يدوي', '/static/lotus-emira-v6.jpg'),
                ('Lotus', 'Eletra 600', 2026, 457000, 0, 5, 5, 'SUV', 2000, 5000, 'SUV كهربائية فاخرة - مدى 600 كم', '/static/lotus-eletra-600.jpg'),
                ('Lotus', 'Eletra 600 Sport SE', 2026, 490000, 0, 5, 5, 'SUV', 2200, 5500, 'مقصورة رياضية + نظام صوت KEF', '/static/lotus-eletra-sport.jpg'),
                ('Lotus', 'Eletra 900 Sport', 2026, 623000, 0, 5, 5, 'SUV', 2500, 6500, '918 حصان + 0-100 في 2.9 ثانية', '/static/lotus-eletra-900.jpg'),
                ('Lotus', 'Emeya 600', 2026, 457000, 0, 5, 5, 'سيدان', 2100, 5200, 'سيدان كهربائية فاخرة - مدى 610 كم', '/static/lotus-emeya-600.jpg'),
                ('Lotus', 'Emeya 900 Sport', 2026, 553000, 0, 5, 5, 'سيدان', 2400, 6000, '905 حصان + 0-100 في 2.78 ثانية', '/static/lotus-emeya-900.jpg'),
                ('Lotus', 'Evija', 2026, 4500000, 0, 5, 2, 'هايبركار', 5000, 20000, '1973 حصان - أسرع سيارة كهربائية في العالم - إنتاج محدود 130 وحدة', '/static/lotus-evija.jpg'),
                
                # رينو 2025-2026
                ('Renault', 'Koleos 2.5L 4x2', 2025, 105000, 12.5, 5, 5, 'SUV', 1800, 3500, 'شعار رينو الجديد - شبك أمامي جديد - كاميرا خلفية - جنوط 17 بوصة', '/static/renault-koleos-4x2.jpg'),
                ('Renault', 'Koleos 2.5L 4x4', 2025, 125000, 11.8, 5, 5, 'SUV', 2000, 4000, 'مصابيح LED بالكامل - ركن آلي - شاشة 8.7 بوصة - نظام Bose Sound - مقاعد مهواة', '/static/renault-koleos-4x4.jpg'),
                ('Renault', 'Captur', 2025, 85000, 16.5, 4, 5, 'SUV', 1400, 2800, 'تصميم عصري - أسقف بانورامية - شاشة لمس', '/static/renault-captur.jpg'),
                ('Renault', 'Duster', 2025, 78000, 15.2, 4, 5, 'SUV', 1500, 2700, 'SUV متعددة الاستخدامات - دفع رباعي - متانة عالية', '/static/renault-duster.jpg'),
                ('Renault', 'Clio E-Tech', 2026, 87000, 21.5, 5, 5, 'هاتشباك', 1300, 2600, 'تقنية هجينة - شاشات مزدوجة 10.1 بوصة - مصابيح LED على شكل C', '/static/renault-clio.jpg'),
                ('Renault', 'Megane', 2026, 95000, 16.0, 5, 5, 'سيدان', 1500, 3000, 'شاشة عدادات رقمية - نظام ملاحة - كاميرا خلفية', '/static/renault-megane.jpg'),
                ('Renault', 'Master L2H2', 2026, 105800, 10.5, 3, 3, 'فان', 2200, 4500, 'محرك ديزل 2.3 لتر - 125 حصان - ناقل يدوي 6 سرعات - دفع أمامي', '/static/renault-master-l2h2.jpg'),
                ('Renault', 'Master L4H3', 2026, 129950, 10.0, 3, 3, 'فان', 2500, 5000, 'محرك ديزل 2.3 لتر - 125 حصان - ناقل يدوي 6 سرعات - دفع خلفي - حمولة 1638 كجم', '/static/renault-master-l4h3.jpg'),
            ]
            cursor.executemany('''
                INSERT INTO cars 
                (make, model, year, price, fuel_efficiency, safety_rating, seats, car_type, maintenance_cost, spare_parts_cost, promotion, image_url)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', cars_data)
            db.commit()
        db.commit()