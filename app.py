from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "faris_secret"

users = [
    {
        "username": "admin",
        "password": "admin123",
        "role": "admin"
    }
]

orders = []
returns = []

products = [
    {
        "id": 1,
        "name": "Laptop ASUS",
        "price": 8500000,
        "stock": 10,
        "description": "Laptop tangguh dengan prosesor Intel Core i5 generasi terbaru, RAM 8GB, dan SSD 512GB. Sangat cocok untuk multitasking, desain grafis ringan, serta kebutuhan kerja maupun kuliah sehari-hari. Desainnya ramping sehingga mudah dibawa ke mana saja.",
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 2,
        "name": "Mouse Logitech",
        "price": 250000,
        "stock": 25,
        "description": "Mouse nirkabel premium dengan desain ergonomis yang memanjakan tangan Anda. Dilengkapi sensor optik presisi tinggi dan baterai yang tahan hingga 12 bulan. Sempurna untuk meningkatkan produktivitas tanpa gangguan kabel.",
        "image": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 3,
        "name": "Keyboard Mechanical",
        "price": 750000,
        "stock": 15,
        "description": "Keyboard mechanical sejati dengan switch biru (blue switch) yang memberikan sensasi ketikan tactile dan suara klik memuaskan. Dilengkapi lampu latar RGB dengan 10+ mode pencahayaan yang bisa dikustomisasi, ideal untuk gaming kompetitif.",
        "image": "https://images.unsplash.com/photo-1595225476474-87563907a212?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 4,
        "name": "Smartphone Samsung Galaxy",
        "price": 12000000,
        "stock": 8,
        "description": "Perangkat pintar kelas atas dengan layar Super AMOLED 6.5 inci beresolusi tinggi. Dilengkapi sistem multi-kamera 64MP untuk hasil foto setara profesional, baterai besar dengan pengisian daya super cepat, dan performa gaming tanpa lag.",
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 5,
        "name": "Headphone Bluetooth Sony",
        "price": 2500000,
        "stock": 20,
        "description": "Nikmati pengalaman musik paling imersif dengan fitur Active Noise Cancelling (ANC) terkemuka di industri. Memiliki daya tahan baterai hingga 30 jam, mikrofon ganda untuk panggilan super jernih, dan bantalan telinga yang empuk untuk kenyamanan sepanjang hari.",
        "image": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 6,
        "name": "Monitor Dell UltraSharp",
        "price": 5500000,
        "stock": 12,
        "description": "Monitor 27 inci beresolusi 4K UHD yang menghadirkan akurasi warna luar biasa untuk profesional kreatif. Didesain dengan bezel sangat tipis (InfinityEdge) dan stand ergonomis yang bisa diputar, dimiringkan, serta disesuaikan ketinggiannya.",
        "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 7,
        "name": "Smartwatch Minimalis",
        "price": 3000000,
        "stock": 30,
        "description": "Jam tangan pintar elegan yang berfungsi ganda sebagai asisten kesehatan Anda. Memonitor detak jantung, pelacak tidur otomatis, sensor oksigen darah (SpO2), dan kompatibel dengan iOS maupun Android. Tahan air hingga kedalaman 50 meter.",
        "image": "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 8,
        "name": "Kamera Mirrorless Alpha",
        "price": 15000000,
        "stock": 5,
        "description": "Kamera mirrorless andalan dengan sensor full-frame 24.2MP dan sistem autofokus tercepat di kelasnya. Mampu merekam video 4K dengan profil warna sinematik. Sangat ringan dan cocok untuk content creator profesional, vlogger, maupun fotografer.",
        "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 9,
        "name": "Tablet Pro 11-inch",
        "price": 11500000,
        "stock": 18,
        "description": "Perpaduan sempurna antara performa laptop dan portabilitas tablet. Memiliki chipset kencang, dukungan pena digital (stylus) untuk menggambar, serta layar ProMotion 120Hz yang sangat responsif. Alternatif terbaik untuk desainer dan pelajar.",
        "image": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 10,
        "name": "Speaker Portable RGB",
        "price": 1200000,
        "stock": 40,
        "description": "Speaker portabel ringkas dengan suara bass yang menggelegar dan memukau ruangan Anda. Tampil beda dengan cincin lampu RGB yang menyala mengikuti irama musik. Tersertifikasi IP67 yang membuatnya tahan air, debu, dan siap diajak ke pantai.",
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 11,
        "name": "Konsol Game Generasi 5",
        "price": 8500000,
        "stock": 2,
        "description": "Evolusi pengalaman bermain game yang sesungguhnya. Dibekali SSD berkecepatan ultra tinggi untuk waktu loading instan, teknologi ray-tracing yang menghadirkan grafis hiper-realistis, serta kontroler adaptif dengan haptic feedback yang tak tertandingi.",
        "image": "https://images.unsplash.com/photo-1606144042874-5517da7e6417?w=800&auto=format&fit=crop&q=60"
    },
    {
        "id": 12,
        "name": "Drone Quadcopter Pro",
        "price": 13500000,
        "stock": 7,
        "description": "Sistem fotografi udara canggih yang bisa diterbangkan oleh siapa saja. Dilengkapi kamera stabil gimbal 3-sumbu dengan sensor CMOS untuk video 4K jernih. Memiliki sensor anti-tabrak 360 derajat, mode pelacakan objek otomatis, dan baterai tahan lama.",
        "image": "https://images.unsplash.com/photo-1507582020474-9a35b7d455d9?w=800&auto=format&fit=crop&q=60"
    }
]

@app.route('/')
def index():
    username = session.get("username")
    role = session.get("role")
    return render_template("index.html", products=products, username=username, role=role)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        users.append({
            "username": request.form['username'],
            "password": request.form['password'],
            "role": "user"
        })
        return redirect(url_for('login'))

    return render_template("register.html")


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        for user in users:
            if user["username"] == username and user["password"] == password:
                session["username"] = username
                session["role"] = user["role"]

                if user["role"] == "admin":
                    return redirect(url_for('admin_dashboard'))

                return redirect(url_for('index'))

    return render_template("login.html")


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/checkout/<int:id>', methods=['GET', 'POST'])
def checkout(id):
    product = next((p for p in products if p["id"] == id), None)

    if not product:
        return "Produk tidak ditemukan"

    if request.method == 'POST':
        quantity = int(request.form['quantity'])

        if quantity > product["stock"]:
            return "Stok tidak mencukupi!"

        total = quantity * product["price"]
        product["stock"] -= quantity

        orders.append({
            "id": len(orders) + 1,
            "username": session.get("username", "Guest"),
            "product_name": product["name"],
            "quantity": quantity,
            "total_price": total,
            "payment_status": "Lunas",
            "delivery_status": "Diproses"
        })

        return redirect(url_for('orders_page'))

    return render_template("checkout.html", product=product)


@app.route('/orders')
def orders_page():
    return render_template("orders.html", orders=orders)


@app.route('/return/<int:order_id>', methods=['GET', 'POST'])
def return_product(order_id):
    if request.method == 'POST':
        reason = request.form['reason']

        returns.append({
            "order_id": order_id,
            "reason": reason,
            "status": "Menunggu Review"
        })

        return redirect(url_for('orders_page'))

    return render_template("return.html", order_id=order_id)


@app.route('/admin')
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect(url_for('login'))

    return render_template(
        "admin.html",
        products=products,
        orders=orders,
        returns=returns
    )


@app.route('/update-delivery/<int:order_id>/<status>')
def update_delivery(order_id, status):
    for order in orders:
        if order["id"] == order_id:
            order["delivery_status"] = status
            break

    return redirect(url_for('admin_dashboard'))


if __name__ == '__main__':
    app.run(debug=True)