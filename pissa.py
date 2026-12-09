import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class PizzaOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lezzet Pizza - Online Sipariş Sistemi")
        self.root.geometry("1240x780")
        self.root.minsize(900, 600)

        # Pizza Seçenekleri, Fiyatları ve Standart İçerikleri
        self.pizzas = {
            "Küçük Boy (25 cm)": {
                "price": 150.0,
                "ingredients": ["Mozzarella Peyniri", "Özel Pizza Sosu"]
            },
            "Orta Boy (30 cm)": {
                "price": 220.0,
                "ingredients": ["Mozzarella Peyniri", "Özel Pizza Sosu", "Sucuk"]
            },
            "Büyük Boy (35 cm)": {
                "price": 290.0,
                "ingredients": ["Mozzarella Peyniri", "Özel Pizza Sosu", "Sucuk", "Mantar", "Mısır"]
            },
            "Aile Boyu (40 cm)": {
                "price": 360.0,
                "ingredients": ["Mozzarella Peyniri", "Özel Pizza Sosu", "Sucuk", "Salam", "Mantar", "Zeytin", "Mısır", "Biber"]
            }
        }

        self.crust_prices = {
            "Klasik Hamur": 0.0,
            "İnce Hamur": 10.0,
            "Peynir Dolgulu Kenar": 35.0,
            "Sarımsaklı & Baharatlı Kenar": 25.0
        }

        self.topping_prices = {
            "Sucuk": 25.0, "Mantar": 15.0, "Mısır": 12.0, "Zeytin": 12.0,
            "Kaşar / Mozzarella": 20.0, "Jalapeno Biber": 15.0,
            "Kekik / Fesleğen": 8.0, "Salam": 22.0
        }

        self.drink_prices = {
            "Kutu Kola (330ml)": 40.0,
            "Fanta (330ml)": 40.0,
            "Sprite (330ml)": 40.0,
            "Ice Tea Şeftali (330ml)": 40.0,
            "Ice Tea Limon (330ml)": 40.0,
            "Ayran (300ml)": 25.0,
            "Su (500ml)": 15.0
        }

        self.side_prices = {
            "Patates Kızartması": 55.0,
            "Patates (Büyük Boy)": 75.0,
            "Patates (Dev Boy)": 95.0,
            "Patates (Kova Boy)": 125.0,
            "Soğan Halkası (4'lü)": 30.0,
            "Soğan Halkası (8'li)": 50.0,
            "Ranch Sos": 15.0,
            "Sarımsaklı Mayonez": 15.0,
            "Barbekü (BBQ) Sos": 15.0,
            "Acı Sos (Sweet Chili)": 15.0,
            "Cheddar Sos": 20.0,
            "Ketçap & Mayonez": 10.0
        }

        # Sepet ve Seçim Takip Yapıları
        self.cart = []
        default_pizza = list(self.pizzas.keys())[1] # Varsayılan Orta Boy
        self.selected_pizza = tk.StringVar(value=default_pizza)
        self.selected_crust = tk.StringVar(value="Klasik Hamur")
        self.removed_ingredients = set()
        self.ingredient_buttons = {}

        self.topping_vars = {}
        self.drink_vars = {}
        self.side_vars = {}

        self.customer_name_var = tk.StringVar()
        self.customer_phone_var = tk.StringVar()

        self._setup_styles()
        self._build_ui()
        self._render_pizza_ingredients()
        self.update_live_price()

    def _setup_styles(self):
        try:
            self.style = ttk.Style()
            self.style.theme_use("clam")
        except tk.TclError:
            pass

        self.style.configure("Price.TLabel", font=("Segoe UI", 16, "bold"), foreground="#2e7d32")
        self.style.configure("Accent.TButton", font=("Segoe UI", 11, "bold"), background="#b71c1c", foreground="white")
        self.style.configure("AddCart.TButton", font=("Segoe UI", 10, "bold"), background="#1976d2", foreground="white")
        self.style.configure("AddExtra.TButton", font=("Segoe UI", 9, "bold"), background="#455a64", foreground="white")
        self.style.map("Accent.TButton", background=[("active", "#d32f2f")])
        self.style.map("AddCart.TButton", background=[("active", "#1565c0")])
        self.style.map("AddExtra.TButton", background=[("active", "#37474f")])

    def _build_ui(self):
        # Üst Başlık
        header_frame = tk.Frame(self.root, bg="#b71c1c", height=52)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        tk.Label(
            header_frame, text="🍕 Lezzet Pizza - Sipariş Oluşturma",
            font=("Segoe UI", 16, "bold"), bg="#b71c1c", fg="white"
        ).pack(pady=10)

        # --- TÜM EKRAN İÇİN KAYDIRILABİLİR (SCROLLABLE) ALAN ---
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(main_container, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=self.canvas.yview)

        self.content_frame = ttk.Frame(self.canvas, padding=12)

        self.content_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas_window = self.canvas.create_window((0, 0), window=self.content_frame, anchor="nw")

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(self.canvas_window, width=e.width)
        )

        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Fare tekerleği ile tüm sayfayı kaydırma
        self.root.bind_all("<MouseWheel>", self._on_mousewheel)

        # İçerik Düzeni (Grid)
        self.content_frame.columnconfigure(0, weight=3)
        self.content_frame.columnconfigure(1, weight=2)

        left_frame = ttk.Frame(self.content_frame)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        right_frame = ttk.Frame(self.content_frame)
        right_frame.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        # --- SOL PANEL: ÜRÜN SEÇİMLERİ ---
        ttk.Label(left_frame, text="1. Ürün Seçimleri", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 3))

        # Pizza Seçimi ve İçerik Çıkarma
        pizza_group = ttk.LabelFrame(left_frame, text=" Pizza ", padding=7)
        pizza_group.pack(fill=tk.X, pady=3)

        for pizza_name, info in self.pizzas.items():
            ing_str = ", ".join(info["ingredients"])
            text = f"{pizza_name} - ({ing_str}) - {info['price']:.2f} TL"
            ttk.Radiobutton(
                pizza_group, text=text, variable=self.selected_pizza,
                value=pizza_name, command=self._on_pizza_change
            ).pack(anchor=tk.W, pady=1)

        # Seçili Pizzanın Malzemeleri (Çıkarma Butonları)
        ttk.Separator(pizza_group, orient="horizontal").pack(fill=tk.X, pady=5)
        ttk.Label(
            pizza_group,
            text="Pizza İçeriği (Çıkarmak istediğiniz malzemeye tıklayın):",
            font=("Segoe UI", 9, "bold"), foreground="#424242"
        ).pack(anchor=tk.W, pady=(0, 3))

        self.ingredients_container = ttk.Frame(pizza_group)
        self.ingredients_container.pack(fill=tk.X)

        # Kenar / Hamur Tipi (2x2 Grid)
        crust_group = ttk.LabelFrame(left_frame, text=" Kenar / Hamur Tipi ", padding=7)
        crust_group.pack(fill=tk.X, pady=3)
        r, c = 0, 0
        for crust, price in self.crust_prices.items():
            price_text = f" (+{price:.2f} TL)" if price > 0 else " (Ücretsiz)"
            ttk.Radiobutton(
                crust_group, text=f"{crust}{price_text}", variable=self.selected_crust,
                value=crust, command=self.update_live_price
            ).grid(row=r, column=c, sticky=tk.W, padx=8, pady=1)
            c += 1
            if c > 1:
                c, r = 0, r + 1

        # Ek Malzemeler (+ / - Sayaçlı)
        toppings_group = ttk.LabelFrame(left_frame, text=" Ek Malzemeler ", padding=7)
        toppings_group.pack(fill=tk.X, pady=3)
        self._build_counter_grid(toppings_group, self.topping_prices, self.topping_vars, cols=2)

        # İçecekler (+ / - Sayaçlı - Ayrı Kategori)
        drinks_group = ttk.LabelFrame(left_frame, text=" İçecekler ", padding=7)
        drinks_group.pack(fill=tk.X, pady=3)
        self._build_counter_grid(drinks_group, self.drink_prices, self.drink_vars, cols=2)

        # Yan Ürünler (+ / - Sayaçlı - Ayrı Kategori)
        sides_group = ttk.LabelFrame(left_frame, text=" Yan Ürünler ", padding=7)
        sides_group.pack(fill=tk.X, pady=3)
        self._build_counter_grid(sides_group, self.side_prices, self.side_vars, cols=3)

        # Alt Tutar ve Sepete Ekleme Butonları
        add_frame = ttk.Frame(left_frame, padding=4)
        add_frame.pack(fill=tk.X, pady=8)

        self.live_item_price_label = ttk.Label(
            add_frame, text="Seçim Tutarı: 0.00 TL",
            font=("Segoe UI", 11, "bold"), foreground="#1976d2"
        )
        self.live_item_price_label.pack(side=tk.LEFT, padx=(0, 10))

        add_btn = ttk.Button(
            add_frame, text="PİZZAYI SEPETE EKLE 🛒",
            style="AddCart.TButton", command=lambda: self.add_to_cart(include_pizza=True)
        )
        add_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(4, 0))

        only_extras_btn = ttk.Button(
            add_frame, text="Sadece İçecek/Yan Ürün Ekle",
            style="AddExtra.TButton", command=lambda: self.add_to_cart(include_pizza=False)
        )
        only_extras_btn.pack(side=tk.RIGHT, padx=(0, 4))

        # --- SAĞ PANEL: SEPET & MÜŞTERİ BİLGİLERİ ---
        ttk.Label(right_frame, text="2. Sipariş Özeti", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 3))

        cart_group = ttk.LabelFrame(right_frame, text=" Sepetim ", padding=8)
        cart_group.pack(fill=tk.BOTH, expand=True, pady=3)

        self.cart_text = tk.Text(cart_group, height=16, width=34, wrap=tk.WORD, font=("Consolas", 10))
        text_scroll = ttk.Scrollbar(cart_group, command=self.cart_text.yview)
        self.cart_text.configure(yscrollcommand=text_scroll.set)
        self.cart_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.cart_text.config(state=tk.DISABLED)

        cust_group = ttk.LabelFrame(right_frame, text=" Müşteri Bilgileri ", padding=8)
        cust_group.pack(fill=tk.X, pady=4)
        ttk.Label(cust_group, text="Ad Soyad:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(cust_group, textvariable=self.customer_name_var).grid(row=0, column=1, sticky="ew", padx=5, pady=2)
        ttk.Label(cust_group, text="Telefon/Adres:").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Entry(cust_group, textvariable=self.customer_phone_var).grid(row=1, column=1, sticky="ew", padx=5, pady=2)
        cust_group.columnconfigure(1, weight=1)

        price_box = ttk.Frame(right_frame, relief="solid", borderwidth=1, padding=12)
        price_box.pack(fill=tk.X, pady=6)
        ttk.Label(price_box, text="ÖDENECEK TOPLAM TUTAR", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W)
        self.total_price_label = ttk.Label(price_box, text="0.00 TL", style="Price.TLabel")
        self.total_price_label.pack(anchor=tk.E)

        btn_frame = ttk.Frame(right_frame)
        btn_frame.pack(fill=tk.X, pady=4)
        ttk.Button(btn_frame, text="Sepeti Boşalt", command=self.clear_cart).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=5)
        ttk.Button(btn_frame, text="Siparişi Tamamla", style="Accent.TButton", command=self.submit_order).pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0), ipady=5)

    def _on_mousewheel(self, event):
        """Fare sepet kutusunun üzerindeyse sepeti, diğer yerlerdeyse ana sayfayı kaydırır."""
        widget = self.root.winfo_containing(event.x_root, event.y_root)
        if widget and isinstance(widget, tk.Text):
            return
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _build_counter_grid(self, parent, items_dict, vars_dict, cols=2):
        """Her ürün için [-] Adet [+] kontrol satırları oluşturur."""
        r, c = 0, 0
        for name, price in items_dict.items():
            var = tk.IntVar(value=0)
            vars_dict[name] = var

            cell = ttk.Frame(parent)
            cell.grid(row=r, column=c, sticky="ew", padx=6, pady=2)
            parent.columnconfigure(c, weight=1)

            lbl = ttk.Label(cell, text=f"{name} (+{price:.0f} TL)", font=("Segoe UI", 9))
            lbl.pack(side=tk.LEFT)

            ctrl = ttk.Frame(cell)
            ctrl.pack(side=tk.RIGHT)

            btn_minus = tk.Button(
                ctrl, text="-", width=2, font=("Segoe UI", 8, "bold"),
                bg="#eeeeee", relief="groove",
                command=lambda v=var: self._change_qty(v, -1)
            )
            btn_minus.pack(side=tk.LEFT)

            qty_lbl = ttk.Label(ctrl, textvariable=var, width=2, anchor="center", font=("Segoe UI", 9, "bold"))
            qty_lbl.pack(side=tk.LEFT, padx=2)

            btn_plus = tk.Button(
                ctrl, text="+", width=2, font=("Segoe UI", 8, "bold"),
                bg="#e3f2fd", fg="#0d47a1", relief="groove",
                command=lambda v=var: self._change_qty(v, 1)
            )
            btn_plus.pack(side=tk.LEFT)

            c += 1
            if c >= cols:
                c, r = 0, r + 1

    def _change_qty(self, var, delta):
        new_val = max(0, var.get() + delta)
        var.set(new_val)
        self.update_live_price()

    def _on_pizza_change(self):
        self.removed_ingredients.clear()
        self._render_pizza_ingredients()
        self.update_live_price()

    def _render_pizza_ingredients(self):
        for widget in self.ingredients_container.winfo_children():
            widget.destroy()
        self.ingredient_buttons.clear()

        pizza_name = self.selected_pizza.get()
        ingredients = self.pizzas[pizza_name]["ingredients"]

        for ing in ingredients:
            btn = tk.Button(
                self.ingredients_container,
                text=ing,
                font=("Segoe UI", 8, "bold"),
                bg="#e8f5e9", fg="#1b5e20",
                relief="groove", padx=6, pady=2,
                command=lambda i=ing: self._toggle_ingredient(i)
            )
            btn.pack(side=tk.LEFT, padx=3, pady=2)
            self.ingredient_buttons[ing] = btn

    def _toggle_ingredient(self, ingredient):
        btn = self.ingredient_buttons[ingredient]
        if ingredient in self.removed_ingredients:
            self.removed_ingredients.remove(ingredient)
            btn.config(text=ingredient, bg="#e8f5e9", fg="#1b5e20")
        else:
            self.removed_ingredients.add(ingredient)
            btn.config(text=f"{ingredient} (Çıkarıldı)", bg="#ffebee", fg="#c62828")

    def calculate_current_selection(self):
        pizza_name = self.selected_pizza.get()
        pizza_cost = self.pizzas[pizza_name]["price"] + self.crust_prices[self.selected_crust.get()]

        selected_toppings = {t: var.get() for t, var in self.topping_vars.items() if var.get() > 0}
        toppings_cost = sum(self.topping_prices[t] * qty for t, qty in selected_toppings.items())

        selected_drinks = {d: var.get() for d, var in self.drink_vars.items() if var.get() > 0}
        drinks_cost = sum(self.drink_prices[d] * qty for d, qty in selected_drinks.items())

        selected_sides = {s: var.get() for s, var in self.side_vars.items() if var.get() > 0}
        sides_cost = sum(self.side_prices[s] * qty for s, qty in selected_sides.items())

        total_with_pizza = pizza_cost + toppings_cost + drinks_cost + sides_cost
        return total_with_pizza, pizza_cost + toppings_cost, drinks_cost + sides_cost, selected_toppings, selected_drinks, selected_sides

    def update_live_price(self):
        total_with_pizza, _, _, _, _, _ = self.calculate_current_selection()
        self.live_item_price_label.config(text=f"Seçim Tutarı: {total_with_pizza:.2f} TL")

    def add_to_cart(self, include_pizza=True):
        _, only_pizza_price, only_extras_price, toppings, drinks, sides = self.calculate_current_selection()

        if not include_pizza and not drinks and not sides:
            messagebox.showwarning("Seçim Yok", "Sepete eklemek için en az bir içecek veya yan ürün adedi artırın (+).")
            return

        if include_pizza:
            self.cart.append({
                "type": "pizza",
                "pizza": self.selected_pizza.get(),
                "crust": self.selected_crust.get(),
                "removed": list(self.removed_ingredients),
                "toppings": toppings,
                "price": only_pizza_price
            })

        if drinks or sides:
            self.cart.append({
                "type": "extras",
                "drinks": drinks,
                "sides": sides,
                "price": only_extras_price
            })

        self.render_cart()
        self._reset_selections()

    def _reset_selections(self):
        default_pizza = list(self.pizzas.keys())[1]
        self.selected_pizza.set(default_pizza)
        self.selected_crust.set("Klasik Hamur")
        self.removed_ingredients.clear()
        self._render_pizza_ingredients()

        for var in self.topping_vars.values():
            var.set(0)
        for var in self.drink_vars.values():
            var.set(0)
        for var in self.side_vars.values():
            var.set(0)

        self.update_live_price()

    def render_cart(self):
        self.cart_text.config(state=tk.NORMAL)
        self.cart_text.delete("1.0", tk.END)

        grand_total = 0.0

        if not self.cart:
            self.cart_text.insert(tk.END, "Sepetiniz şu an boş...\nSol panelden ürün ekleyebilirsiniz.")
        else:
            for i, item in enumerate(self.cart, 1):
                grand_total += item["price"]
                self.cart_text.insert(tk.END, f"--- KALEM {i} ---\n")

                if item["type"] == "pizza":
                    self.cart_text.insert(tk.END, f"1 Adet {item['pizza']}\n")
                    self.cart_text.insert(tk.END, f"Kenar: {item['crust']}\n")
                    if item["removed"]:
                        self.cart_text.insert(tk.END, f"Çıkarılan: {', '.join(item['removed'])}\n")
                    if item["toppings"]:
                        top_str = ", ".join(f"{qty} Adet {t}" for t, qty in item["toppings"].items())
                        self.cart_text.insert(tk.END, f"Ek Malzeme: {top_str}\n")
                else:
                    if item["drinks"]:
                        drk_str = ", ".join(f"{qty} Adet {d}" for d, qty in item["drinks"].items())
                        self.cart_text.insert(tk.END, f"İçecekler: {drk_str}\n")
                    if item["sides"]:
                        sid_str = ", ".join(f"{qty} Adet {s}" for s, qty in item["sides"].items())
                        self.cart_text.insert(tk.END, f"Yan Ürünler: {sid_str}\n")

                self.cart_text.insert(tk.END, f"Ara Tutar: {item['price']:.2f} TL\n\n")

        self.cart_text.config(state=tk.DISABLED)
        self.total_price_label.config(text=f"{grand_total:.2f} TL")

    def clear_cart(self):
        self.cart.clear()
        self.render_cart()

    def submit_order(self):
        if not self.cart:
            messagebox.showwarning("Boş Sepet", "Sipariş vermek için önce sepete ürün eklemelisiniz!")
            return

        name = self.customer_name_var.get().strip()
        contact = self.customer_phone_var.get().strip()

        if not name:
            messagebox.showwarning("Eksik Bilgi", "Lütfen müşteri ad ve soyadını giriniz.")
            return

        order_date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        grand_total = sum(item["price"] for item in self.cart)

        receipt = f"====================================\n"
        receipt += f"           SİPARİŞ ÖZETİ            \n"
        receipt += f"====================================\n"
        receipt += f"Tarih/Saat : {order_date}\n"
        receipt += f"Müşteri    : {name}\n"
        receipt += f"İletişim   : {contact or 'Belirtilmedi'}\n"
        receipt += f"------------------------------------\n"

        for i, item in enumerate(self.cart, 1):
            if item["type"] == "pizza":
                receipt += f"{i}. 1 Adet {item['pizza']} ({item['crust']})\n"
                if item["removed"]:
                    receipt += f"   - Çıkarılan: {', '.join(item['removed'])}\n"
                if item["toppings"]:
                    top_str = ", ".join(f"{qty} Adet {t}" for t, qty in item["toppings"].items())
                    receipt += f"   + Ek Malzeme: {top_str}\n"
            else:
                receipt += f"{i}. İçecek & Yan Ürünler:\n"
                if item["drinks"]:
                    drk_str = ", ".join(f"{qty} Adet {d}" for d, qty in item["drinks"].items())
                    receipt += f"   + İçecek: {drk_str}\n"
                if item["sides"]:
                    sid_str = ", ".join(f"{qty} Adet {s}" for s, qty in item["sides"].items())
                    receipt += f"   + Yan Ürün: {sid_str}\n"
            receipt += f"   Tutar: {item['price']:.2f} TL\n\n"

        receipt += f"------------------------------------\n"
        receipt += f"TOPLAM TUTAR: {grand_total:.2f} TL\n"
        receipt += f"===================================="

        try:
            with open("siparis_kayitlari.txt", "a", encoding="utf-8") as f:
                f.write(receipt + "\n\n")
        except Exception as e:
            messagebox.showerror("Hata", f"Dosya kaydedilirken bir hata oluştu:\n{e}")
            return

        messagebox.showinfo("Sipariş Alındı", f"Siparişiniz başarıyla oluşturuldu!\n\n{receipt}")

        self.clear_cart()
        self.customer_name_var.set("")
        self.customer_phone_var.set("")
        self._open_rating_dialog(name, order_date)

    def _open_rating_dialog(self, customer_name, order_date):
        """Sipariş sonrası 1-5 yıldız değerlendirme penceresi açar."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Hizmet Değerlendirmesi")
        dialog.geometry("380x220")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()

        rating_var = tk.IntVar(value=0)
        rating_texts = {
            1: "1 Yıldız - Çok Kötü",
            2: "2 Yıldız - Kötü",
            3: "3 Yıldız - Orta",
            4: "4 Yıldız - İyi",
            5: "5 Yıldız - Mükemmel"
        }

        ttk.Label(
            dialog, text="Sipariş deneyiminizi değerlendirir misiniz?",
            font=("Segoe UI", 11, "bold")
        ).pack(pady=(18, 10))

        stars_frame = ttk.Frame(dialog)
        stars_frame.pack(pady=5)

        status_label = ttk.Label(dialog, text="Lütfen 1 ile 5 arasında yıldız seçin", font=("Segoe UI", 9), foreground="#616161")
        status_label.pack(pady=5)

        star_buttons = []

        def select_star(score):
            rating_var.set(score)
            status_label.config(text=rating_texts[score], foreground="#e65100")
            for idx, btn in enumerate(star_buttons, 1):
                btn.config(fg="#ffb300" if idx <= score else "#bdbdbd")

        for i in range(1, 6):
            btn = tk.Button(
                stars_frame, text="★", font=("Segoe UI", 22),
                fg="#bdbdbd", bd=0, cursor="hand2",
                command=lambda s=i: select_star(s)
            )
            btn.pack(side=tk.LEFT, padx=4)
            star_buttons.append(btn)

        def save_rating():
            score = rating_var.get()
            if score == 0:
                messagebox.showwarning("Puan Seçilmedi", "Lütfen göndermeden önce yıldız seçiniz.", parent=dialog)
                return
            try:
                with open("siparis_kayitlari.txt", "a", encoding="utf-8") as f:
                    f.write(f"[DEĞERLENDİRME] {order_date} | {customer_name} | Puan: {score}/5 ({'★' * score})\n\n")
            except Exception:
                pass
            messagebox.showinfo("Teşekkürler", "Değerlendirmeniz kaydedildi. Afiyet olsun!", parent=dialog)
            dialog.destroy()

        btn_row = ttk.Frame(dialog)
        btn_row.pack(pady=12)
        ttk.Button(btn_row, text="Değerlendirmeyi Gönder", style="Accent.TButton", command=save_rating).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Kapat", command=dialog.destroy).pack(side=tk.LEFT, padx=6)

if __name__ == "__main__":
    root = tk.Tk()
    app = PizzaOrderApp(root)
    root.mainloop()