from flask import Flask, render_template, request, redirect, url_for, session, jsonify, g
import random
import time
from models import get_db, close_db, init_db

app = Flask(__name__)
app.static_folder = 'static'
app.secret_key = 'your-secret-key-here-change-it'  # غيرها بمفتاح آمن في الإنتاج

# قاموس الترجمة
translations = {
    'ar': {
        'home': 'الرئيسية',
        'consultation': 'الاستشارة',
        'about': 'عن البرنامج',
        'wallan': 'مجموعة الوعلان',
        'idea': 'بداية الفكرة',
        'join': 'انضمام معنا',
        'footer': 'تم بناؤه بواسطة فارس (AOU) - مدعوم بالذكاء الاصطناعي',
        'about_content': 'AutoMatch AI هو نظام ذكاء اصطناعي متطور يساعدك في اختيار السيارة الأنسب لك بناءً على احتياجاتك الشخصية، ميزانيتك، وأسلوب حياتك. نقوم بتحليل أكثر من 50 معياراً لنقدم لك أفضل 10 خيارات مع تبرير دقيق.',
        'wallan_content': 'تعد مجموعة الوعلان واحدة من أكبر شركات السيارات في المملكة، حيث تمثل علامات تجارية رائدة مثل هيونداي، جيلي، جينسيس، زيكر، لوتس، ورينو. تمتلك المجموعة أسطولاً متنوعاً يلبي جميع الاحتياجات.',
        'idea_content': 'انطلقت فكرة AutoMatch AI من خبرة عملية في وكالات السيارات، حيث لاحظنا حيرة العملاء وكثرة الخيارات. قررنا استخدام الذكاء الاصطناعي لتبسيط عملية الشراء وتقديم توصيات مخصصة لكل عميل.',
        'start_consultation': 'ابدأ الاستشارة',
        'start_consultation_desc': 'اضغط هنا لتبدأ رحلة اختيار سيارتك المثالية',
        'features_title': 'ميزات قيد التطوير',
        'insurance_calc': 'حاسبة التأمين للفرد',
        'insurance_desc': 'سنوفر لك تقديراً دقيقاً لتكلفة التأمين بناءً على بياناتك',
        'bank_offers': 'عروض البنوك الحالية',
        'bank_offers_desc': 'أحدث عروض التمويل والبطاقات الائتمانية للسيارات',
        'import_costs': 'تكاليف الاستيراد',
        'import_costs_desc': 'احسب تكلفة استيراد سيارتك المفضلة من الخارج',
        'user_login': 'دخول المستخدم',
        'admin_login': 'دخول الأدمن',
        'phone_placeholder': 'رقم الجوال (05XXXXXXXX)',
        'send_code': 'إرسال كود التحقق',
        'username': 'اسم المستخدم',
        'password': 'كلمة المرور',
        'login': 'دخول',
        'invalid_phone': 'رقم غير صالح. يجب أن يبدأ بـ 05 ويتكون من 10 أرقام.',
        'invalid_credentials': 'اسم المستخدم أو كلمة المرور غير صحيحة',
        'verify_code_title': 'تحقق من الكود',
        'verify_code_desc': 'أدخل الكود المكون من 4 أرقام الذي أرسلناه إلى واتساب',
        'code_placeholder': '1234',
        'verify': 'تحقق',
        'incorrect_code': 'الكود غير صحيح',
        'profile_title': 'أكمل بياناتك',
        'full_name': 'الاسم الكامل',
        'age': 'العمر',
        'gender': 'الجنس',
        'male': 'ذكر',
        'female': 'أنثى',
        'country': 'بلد الإقامة',
        'email': 'البريد الإلكتروني (اختياري)',
        'save': 'حفظ',
        'results_found': 'تم العثور على {count} سيارة تناسب احتياجاتك',
        'no_results': 'لا توجد نتائج. الرجاء العودة وإعادة المحاولة.',
        'back': 'العودة للاستبيان',
        'image_path': 'مسار الصورة: {path}',
        'promotion': 'عرض',
        'match_percentage': 'نسبة المطابقة',
    },
    'en': {
        'home': 'Home',
        'consultation': 'Consultation',
        'about': 'About',
        'wallan': 'Al-Wallan Group',
        'idea': 'The Idea',
        'join': 'Join Us',
        'footer': 'Built by Faris (AOU) - Powered by AI',
        'about_content': 'AutoMatch AI is an advanced artificial intelligence system that helps you choose the most suitable car based on your personal needs, budget, and lifestyle. We analyze over 50 criteria to provide you with the top 10 options with accurate justification.',
        'wallan_content': 'Al-Wallan Group is one of the largest car companies in the Kingdom, representing leading brands such as Hyundai, Geely, Genesis, Zeekr, Lotus, and Renault. The group has a diverse fleet that meets all needs.',
        'idea_content': 'The idea of AutoMatch AI started from practical experience in car agencies, where we noticed customer confusion and too many choices. We decided to use artificial intelligence to simplify the purchasing process and provide personalized recommendations for each customer.',
        'start_consultation': 'Start Consultation',
        'start_consultation_desc': 'Click here to begin your journey to find your perfect car',
        'features_title': 'Features in Development',
        'insurance_calc': 'Individual Insurance Calculator',
        'insurance_desc': 'We will provide you with an accurate estimate of insurance costs based on your data',
        'bank_offers': 'Current Bank Offers',
        'bank_offers_desc': 'Latest financing offers and credit cards for cars',
        'import_costs': 'Import Costs',
        'import_costs_desc': 'Calculate the cost of importing your favorite car from abroad',
        'user_login': 'User Login',
        'admin_login': 'Admin Login',
        'phone_placeholder': 'Mobile number (05XXXXXXXX)',
        'send_code': 'Send Verification Code',
        'username': 'Username',
        'password': 'Password',
        'login': 'Login',
        'invalid_phone': 'Invalid number. Must start with 05 and be 10 digits.',
        'invalid_credentials': 'Invalid username or password',
        'verify_code_title': 'Verify Code',
        'verify_code_desc': 'Enter the 4-digit code we sent to WhatsApp',
        'code_placeholder': '1234',
        'verify': 'Verify',
        'incorrect_code': 'Incorrect code',
        'profile_title': 'Complete Your Data',
        'full_name': 'Full Name',
        'age': 'Age',
        'gender': 'Gender',
        'male': 'Male',
        'female': 'Female',
        'country': 'Country of Residence',
        'email': 'Email (optional)',
        'save': 'Save',
        'results_found': 'Found {count} cars matching your needs',
        'no_results': 'No results. Please go back and try again.',
        'back': 'Back to Questionnaire',
        'image_path': 'Image path: {path}',
        'promotion': 'Offer',
        'match_percentage': 'Match Percentage',
    }
}

@app.before_request
def before_request():
    if 'language' not in session:
        session['language'] = 'ar'
    g.lang = session['language']
    g.t = translations[g.lang]

@app.context_processor
def inject_language():
    return dict(t=g.t, lang=g.lang)

@app.route('/set-language/<lang>')
def set_language(lang):
    if lang in ['ar', 'en']:
        session['language'] = lang
    return redirect(request.referrer or url_for('home'))

# تسجيل الدوال المتعلقة بقاعدة البيانات
@app.teardown_appcontext
def teardown_db(exception):
    close_db(exception)

# تهيئة قاعدة البيانات
init_db(app)

# -------------------- الصفحة الرئيسية --------------------
@app.route('/')
def home():
    return render_template('home.html')

# -------------------- صفحة الأسئلة --------------------
@app.route('/questions')
def questions_page():
    return render_template('index.html')

# -------------------- الحصول على النتائج (AJAX) --------------------
@app.route('/results', methods=['POST'])
def get_results():
    time.sleep(5)
    data = request.get_json()
    budget_range = data.get('budget', '0-50000')
    if '-' in budget_range:
        parts = budget_range.split('-')
        max_budget = float(parts[1])
    else:
        max_budget = 50000
    user_input = {
        'budget': max_budget,
        'seats': int(data.get('seats', 5)),
        'car_type': data.get('car_type', 'الكل'),
        'priority_fuel': data.get('priority_fuel', False),
        'priority_safety': data.get('priority_safety', False),
        'priority_maintenance': data.get('priority_maintenance', False),
        'priority_parts': data.get('priority_parts', False)
    }
    recommendations = recommend_cars(user_input)
    return jsonify(recommendations)

# ------------------- صفحة عرض النتائج --------------------
@app.route('/display_results')
def display_results():
    return render_template('results.html')

# -------------------- خوارزمية التوصية --------------------
def recommend_cars(user_input):
    db = get_db()
    cursor = db.cursor()
    query = "SELECT * FROM cars WHERE 1=1"
    params = []
    if user_input.get('budget'):
        query += " AND price <= ?"
        params.append(user_input['budget'])
    if user_input.get('seats'):
        query += " AND seats >= ?"
        params.append(user_input['seats'])
    if user_input.get('car_type') and user_input['car_type'] != 'الكل':
        query += " AND car_type = ?"
        params.append(user_input['car_type'])
    cursor.execute(query, params)
    cars = cursor.fetchall()
    if not cars:
        query = "SELECT * FROM cars WHERE price <= ? AND seats >= ?"
        params = [user_input['budget'], user_input['seats']]
        cursor.execute(query, params)
        cars = cursor.fetchall()
    if not cars:
        cursor.execute("SELECT * FROM cars")
        cars = cursor.fetchall()
    scored_cars = []
    for car in cars:
        score = 0.0
        budget = user_input.get('budget', car['price'])
        if car['price'] <= budget:
            price_score = (1 - (car['price'] / budget)) * 30 if budget > 0 else 0
            score += max(0, price_score)
        if user_input.get('priority_fuel'):
            score += car['fuel_efficiency'] * 2
        if user_input.get('priority_safety'):
            score += car['safety_rating'] * 5
        if user_input.get('priority_maintenance'):
            maintenance_score = max(0, (3000 - car['maintenance_cost']) / 200)
            score += maintenance_score
        if user_input.get('priority_parts'):
            parts_score = max(0, (5000 - car['spare_parts_cost']) / 400)
            score += parts_score
        if car['promotion']:
            score += 5
        car_dict = dict(car)
        car_dict['score'] = round(score, 2)
        scored_cars.append(car_dict)
    scored_cars.sort(key=lambda x: x['score'], reverse=True)
    return scored_cars[:10]

# -------------------- التحقق من رقم الجوال --------------------
@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if request.method == 'POST':
        phone = request.form.get('phone', '').strip()
        if len(phone) == 10 and phone.startswith('05') and phone.isdigit():
            code = random.randint(1000, 9999)
            session['pending_phone'] = phone
            session['verification_code'] = code
            print(f"📱 كود التحقق المرسل إلى {phone}: {code}")
            return redirect(url_for('verify_code'))
        else:
            return render_template('verify.html', error=g.t['invalid_phone'])
    return render_template('verify.html')

@app.route('/verify-code', methods=['GET', 'POST'])
def verify_code():
    if request.method == 'POST':
        user_code = request.form.get('code', '').strip()
        if user_code.isdigit() and int(user_code) == session.get('verification_code'):
            phone = session.get('pending_phone')
            db = get_db()
            cursor = db.cursor()
            cursor.execute("INSERT OR IGNORE INTO users (phone, verified) VALUES (?, 1)", (phone,))
            db.commit()
            session['user_phone'] = phone
            session.pop('pending_phone', None)
            session.pop('verification_code', None)
            return redirect(url_for('profile'))
        else:
            return render_template('verify_code.html', error=g.t['incorrect_code'])
    return render_template('verify_code.html')

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_phone' not in session:
        return redirect(url_for('verify'))
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        country = request.form.get('country')
        email = request.form.get('email')
        cursor.execute('''
            UPDATE users 
            SET name=?, age=?, gender=?, country=?, email=?, verified=1
            WHERE phone=?
        ''', (name, age, gender, country, email, session['user_phone']))
        db.commit()
        return redirect(url_for('home'))
    cursor.execute("SELECT * FROM users WHERE phone=?", (session['user_phone'],))
    user = cursor.fetchone()
    return render_template('profile.html', user=user)

# -------------------- صفحة الإدارة --------------------
ADMIN_PASSWORD = "admin123"

@app.route('/admin')
def admin_panel():
    password = request.args.get('password')
    if password != ADMIN_PASSWORD:
        return "غير مصرح. الرجاء إضافة ?password=admin123", 401
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM cars ORDER BY make, model")
    cars = cursor.fetchall()
    return render_template('admin.html', cars=cars, password=password)

@app.route('/admin/add', methods=['GET', 'POST'])
def admin_add():
    password = request.args.get('password')
    if password != ADMIN_PASSWORD:
        return "غير مصرح", 401
    if request.method == 'POST':
        make = request.form['make']
        model = request.form['model']
        year = int(request.form['year'])
        price = float(request.form['price'])
        fuel_efficiency = float(request.form['fuel_efficiency'])
        safety_rating = int(request.form['safety_rating'])
        seats = int(request.form['seats'])
        car_type = request.form['car_type']
        maintenance_cost = float(request.form['maintenance_cost'])
        spare_parts_cost = float(request.form['spare_parts_cost'])
        promotion = request.form['promotion']
        image_url = request.form['image_url']
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO cars 
            (make, model, year, price, fuel_efficiency, safety_rating, seats, car_type, maintenance_cost, spare_parts_cost, promotion, image_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (make, model, year, price, fuel_efficiency, safety_rating, seats, car_type, maintenance_cost, spare_parts_cost, promotion, image_url))
        db.commit()
        return redirect(url_for('admin_panel', password=password))
    return render_template('admin_form.html', car=None, password=password)

@app.route('/admin/edit/<int:car_id>', methods=['GET', 'POST'])
def admin_edit(car_id):
    password = request.args.get('password')
    if password != ADMIN_PASSWORD:
        return "غير مصرح", 401
    db = get_db()
    cursor = db.cursor()
    if request.method == 'POST':
        make = request.form['make']
        model = request.form['model']
        year = int(request.form['year'])
        price = float(request.form['price'])
        fuel_efficiency = float(request.form['fuel_efficiency'])
        safety_rating = int(request.form['safety_rating'])
        seats = int(request.form['seats'])
        car_type = request.form['car_type']
        maintenance_cost = float(request.form['maintenance_cost'])
        spare_parts_cost = float(request.form['spare_parts_cost'])
        promotion = request.form['promotion']
        image_url = request.form['image_url']
        cursor.execute('''
            UPDATE cars SET
                make=?, model=?, year=?, price=?, fuel_efficiency=?, safety_rating=?, seats=?, car_type=?, maintenance_cost=?, spare_parts_cost=?, promotion=?, image_url=?
            WHERE id=?
        ''', (make, model, year, price, fuel_efficiency, safety_rating, seats, car_type, maintenance_cost, spare_parts_cost, promotion, image_url, car_id))
        db.commit()
        return redirect(url_for('admin_panel', password=password))
    cursor.execute("SELECT * FROM cars WHERE id=?", (car_id,))
    car = cursor.fetchone()
    return render_template('admin_form.html', car=car, password=password)

@app.route('/admin/delete/<int:car_id>')
def admin_delete(car_id):
    password = request.args.get('password')
    if password != ADMIN_PASSWORD:
        return "غير مصرح", 401
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM cars WHERE id=?", (car_id,))
    db.commit()
    return redirect(url_for('admin_panel', password=password))

# -------------------- تسجيل الدخول الموحد --------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if 'phone' in request.form:
            phone = request.form.get('phone', '').strip()
            if len(phone) == 10 and phone.startswith('05') and phone.isdigit():
                session['pending_phone'] = phone
                code = random.randint(1000, 9999)
                session['verification_code'] = code
                print(f"📱 كود التحقق المرسل إلى {phone}: {code}")
                return redirect(url_for('verify_code'))
            else:
                return render_template('verify.html', login_error=g.t['invalid_phone'])
        elif 'admin_username' in request.form and 'admin_password' in request.form:
            username = request.form['admin_username']
            password = request.form['admin_password']
            if username == 'f69' and password == '696969':
                session['admin_logged_in'] = True
                return redirect(url_for('admin_panel', password='admin123'))
            else:
                return render_template('verify.html', login_error=g.t['invalid_credentials'])
    return render_template('verify.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)