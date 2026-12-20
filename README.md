# 🌐 Ekosistem — Çevrimdışı Afet İletişim ve Bilgi Merkezi

**Ekosistem**, afet, kriz ve altyapı kesintisi gibi internet erişiminin tamamen koptuğu durumlarda hayati önem taşıyan **yerel iletişim** ve **güvenilir bilgiye erişim** ihtiyaçlarını tek bir noktada çözen, taşınabilir ve çevrimdışı bir yerel ağ (LAN) sunucusudur.

Herhangi bir internet bağlantısına ihtiyaç duymadan; aynı Wi-Fi ağına veya yerel yönlendiriciye (router) bağlı cihazlar arasında anlık mesajlaşma ortamı sağlar ve **Kiwix** altyapısıyla önceden indirilmiş dev bilgi arşivlerini (Wikipedia, ilk yardım rehberleri, teknik dokümanlar vb.) tüm ağın kullanımına açar.

---

## ✨ Öne Çıkan Özellikler

* **💬 Sıfır İnternetle Yerel Sohbet:** Aynı yerel ağdaki telefon, tablet ve bilgisayarların tarayıcı üzerinden anında iletişim kurmasını sağlar.
* **📚 Çevrimdışı Dev Kütüphane (Kiwix):** İnternet olmadan tüm Wikipedia arşivine veya özel `.zim` bilgi paketlerine erişim imkânı sunar.
* **⚡ Hafif ve Taşınabilir Mimari:** Tek bir Python dosyası (`ekosistem.py`) üzerinden çalışır; kurulum karmaşası olmadan USB bellekten bile başlatılabilir.
* **🧠 Akıllı Bellek Yönetimi:** Sohbet geçmişini sistemi yormadan bellek üzerinde (son 200 mesaj sınırı ile) tutar.
* **🛡️ Temiz Süreç Yönetimi:** Uygulama kapatıldığında arka planda çalışan `kiwix-serve` sürecini otomatik ve güvenli bir şekilde sonlandırır.

---

## 📂 Proje Yapısı

```text
Ekosistem/
├── ekosistem.py        # Ana Flask sunucusu ve Kiwix süreç yöneticisi
├── kutuphane.zim       # Çevrimdışı bilgi arşivi (Wikipedia vb.)
├── kiwix-serve.exe     # Kiwix yerel içerik sunucusu (Windows)
├── mesajlar.json       # Sohbet veri yapısı
├── LICENSE             # GNU GPL-3.0 Lisans dosyası
└── README.md           # Proje dokümantasyonu
```

---

## 🚀 Kurulum ve Çalıştırma

### 1. Gereksinimler
* **Python 3.8** veya üzeri
* **Flask** kütüphanesi
* İşletim sisteminize uygun `kiwix-serve` çalıştırılabilir dosyası ve bir `.zim` arşivi (`kutuphane.zim`)

### 2. Bağımlılıkları Yükleyin
Terminali veya komut istemcisini proje klasöründe açın ve Flask'ı kurun:
```bash
pip install flask
```

### 3. Sistemi Başlatın
```bash
python ekosistem.py
```

---

## 📱 Ağdaki Diğer Cihazlardan Bağlanma

Uygulama başlatıldığında iki farklı yerel servis ayağa kalkar:

1. **Ana Bilgisayardan Erişim:**
   * **Sohbet Arayüzü:** `http://localhost:5000`
   * **Çevrimdışı Kütüphane:** `http://localhost:8080`

2. **Diğer Telefon ve Bilgisayarlardan Erişim:**
   * Sunucu bilgisayarın yerel IP adresini öğrenin (Windows'ta `ipconfig`, Linux/macOS'ta `ip a` veya `ifconfig` komutuyla `192.168.x.x` formatındaki adresi bulun).
   * Aynı ağa bağlı cihazların tarayıcısına şu adresleri yazın:
     * **Sohbet İçin:** `http://<SUNUCU_IP_ADRESI>:5000`
     * **Kütüphane İçin:** `http://<SUNUCU_IP_ADRESI>:8080`

---

## 🔒 Güvenlik ve Kullanım Notları

* **Güvenilir Ağ Kullanımı:** Sunucu, yerel ağdaki tüm cihazların erişebilmesi için `0.0.0.0` arayüzünde yayın yapar. Şifreleme veya kullanıcı girişi bulunmadığı için yalnızca güvendiğiniz yerel ağlarda çalıştırın.
* **Güvenlik Duvarı (Firewall):** Diğer cihazlar bağlanamıyorsa, sunucu bilgisayarın güvenlik duvarından **5000** ve **8080** portlarına yerel ağ (Private Network) erişim izni verin. Bu portları kesinlikle dış internete (Port Forwarding) açmayın.
* **Veri Gizliliği:** Mesajlar kalıcı olarak diske kaydedilmez; sunucu yeniden başlatıldığında sohbet geçmişi sıfırlanır.

---

## 🤝 Katkıda Bulunma

Bu proje açık kaynaklıdır ve afet hazırlık teknolojilerine katkı sağlamak isteyen herkese açıktır. Hata bildirimleri için **Issue** açabilir, geliştirmeleriniz için **Pull Request** gönderebilirsiniz.

## 📄 Lisans

Bu proje **GNU General Public License v3.0 (GPL-3.0)** ile lisanslanmıştır. Detaylar için `LICENSE` dosyasına göz atabilirsiniz.
