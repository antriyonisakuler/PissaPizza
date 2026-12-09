# PissaPizza
🍕 Lezzet Pizza - Masaüstü Sipariş Sistemi

Python ve Tkinter kullanılarak geliştirilmiş, kullanıcı dostu arayüze sahip masaüstü pizza sipariş oluşturma uygulamasıdır.

Kullanıcılar pizza boyutunu ve hamur tipini seçebilir, standart pizza içeriğinden istemedikleri malzemeleri tek tıkla çıkarabilir, - / + sayaçlarıyla çoklu adetlerde ek malzeme, içecek ve yan ürün ekleyebilir. Sipariş tamamlandığında makbuz yerel dosyaya kaydedilir ve kullanıcıdan 1–5 yıldız arası hizmet değerlendirmesi alınır.

✨ Özellikler

Dinamik Pizza Özelleştirme: Küçük, Orta, Büyük ve Aile boyu seçenekleri arasından seçim yapma ve pizzanın standart malzemelerine tıklayarak istenmeyen malzemeleri çıkarma.

Çoklu Adet Seçimi (- / + Sayaçlar): Ek malzemeler, içecekler ve yan ürünler için adet artırma/azaltma kontrolleri.

Bağımsız Sepet Yönetimi: Her pizzayı kendi özel malzeme seçimleriyle ayrı ayrı sepete ekleyebilme veya yalnızca içecek/yan ürün siparişi oluşturabilme.

Anlık Tutar Hesaplama: Yapılan her seçim ve adet değişikliğinde toplam tutarın canlı olarak güncellenmesi.

Kaydırılabilir Arayüz: Farklı ekran çözünürlüklerine uyum sağlayan fare tekerleği destekli kaydırılabilir pencere yapısı.

Otomatik Makbuz Kaydı: Onaylanan siparişlerin tarih, saat, müşteri bilgisi ve ürün detaylarıyla birlikte siparis_kayitlari.txt dosyasına kaydedilmesi.

1–5 Yıldız Değerlendirme Sistemi: Sipariş tamamlandıktan sonra açılan pencere ile müşteri memnuniyeti puanlaması ve kaydı.

🛠️ Kullanılan Teknolojiler

Dil: Python 3.x

Arayüz Kütüphanesi: tkinter & ttk (Python standart kütüphanesi — harici paket kurulumu gerektirmez)

Tarih/Saat İşlemleri: datetime

🚀 Kurulum ve Çalıştırma

Proje yalnızca Python'un standart kütüphanelerini kullandığı için ekstra bir kütüphane (pip install) kurmanıza gerek yoktur.

Depoyu bilgisayarınıza klonlayın veya dosyaları indirin:

git clone https://github.com/kullanici-adiniz/depo-adiniz.git
cd depo-adiniz


Uygulamayı terminal veya Visual Studio Code üzerinden çalıştırın:

python pissa.py


📁 Proje Yapısı

├── pissa.py                 # Ana uygulama ve arayüz kaynak kodu
├── siparis_kayitlari.txt    # Onaylanan siparişlerin ve yıldız puanlarının kaydedildiği dosya (otomatik oluşur)
└── README.md                # Proje dokümantasyonu


📝 Notlar ve Sınırlar

Uygulama bir sipariş simülasyonu olarak tasarlanmıştır; gerçek bir ödeme (POS) altyapısı veya çevrimiçi veritabanı bağlantısı içermez.

Menü fiyatları ve ürün içerikleri pissa.py içerisindeki PizzaOrderApp sınıfının başlangıç sözlüklerinden kolayca güncellenebilir.

👩‍💻 Geliştirici

Nisa Dilber Çoban
