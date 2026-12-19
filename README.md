# Ekosistem

Afet ve kriz anlarında internet erişimi olmayabilir; ancak iletişim ve güvenilir bilgiye erişim hayati önem taşır. **Ekosistem**, aynı yerel ağa bağlı cihazlar arasında basit bir sohbet alanı sunar ve Kiwix ile önceden indirilen Wikipedia arşivini internet bağlantısı olmadan kullanılabilir hâle getirir.

## Özellikler

- Aynı yerel ağdaki kullanıcılar arasında tarayıcı tabanlı sohbet
- Kiwix üzerinden çevrimdışı Wikipedia ve ZIM kütüphanesi erişimi
- Sohbet geçmişinin bellekte tutulması (en fazla son 200 mesaj)
- Türkçe arayüz ve tek Python dosyasında taşınabilir uygulama mantığı
- Uygulama kapanırken Kiwix sürecinin temiz biçimde durdurulması

## Gereksinimler

- Python 3
- Flask
- İşletim sisteminize uygun Kiwix `kiwix-serve` çalıştırılabilir dosyası
- Çevrimdışı içerik arşivi: `kutuphane.zim`

`kiwix-serve` ve `kutuphane.zim` dosyalarını `ekosistem.py` dosyasıyla aynı klasöre yerleştirin. Windows'ta çalıştırılabilir dosyanın adı `kiwix-serve.exe`, Linux/macOS'ta ise `kiwix-serve` olmalıdır. Kiwix paketinizin gerektirdiği ek dosyaları da ilgili kurulumla birlikte bulundurun.

## Kurulum ve çalıştırma

```bash
pip install flask
python ekosistem.py
```

Uygulamayı başlatan bilgisayarda `http://localhost:5000` adresini açın. Aynı yerel ağa bağlı diğer cihazlardan, sunucu bilgisayarın yerel IP adresiyle `http://<IP_ADRESI>:5000` adresine gidin. Kiwix içeriği `http://<SUNUCU_IP_ADRESI>:8080` üzerinden sunulur.

## Güvenlik ve kullanım notları

- Sunucu, yerel ağdaki cihazların erişebilmesi için `0.0.0.0:5000` üzerinde dinler. Güvendiğiniz ağlarda kullanın; uygulamada kimlik doğrulama veya şifreleme bulunmaz.
- Mesajlar diske yazılmaz; uygulama yeniden başladığında sohbet geçmişi silinir.
- Bilgisayarın güvenlik duvarında gerekirse 5000 (sohbet) ve 8080 (Kiwix) portlarına yalnızca yerel ağdan erişime izin verin. Bu portları doğrudan internete açmayın.
- Çevrimdışı kütüphanenin içeriği, önceden edinilmiş ve `kutuphane.zim` olarak adlandırılmış bir ZIM arşivine bağlıdır.
