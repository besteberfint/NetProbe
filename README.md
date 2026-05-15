# 🛡️ NetProbe

**NetProbe**, Python `socket` kütüphanesi kullanılarak geliştirilmiş, düşük seviyeli (low-level) bir **TCP Port Scanner** aracıdır.

Sızma testlerinin **Scanning (Tarama)** aşaması için tasarlanan bu araç, hedef IP üzerindeki açık portları ve çalışan servisleri tespit etmek amacıyla doğrudan ağ katmanında iletişim kurar.

---

## ✨ Öne Çıkan Özellikler

- 🔌 **Native Socket Implementation**  
  Herhangi bir dış bağımlılık (Nmap vb.) gerektirmez.

- 🌐 **TCP Connect Scanning**  
  TCP Three-Way Handshake mantığıyla çalışarak açık portları tespit eder.

- ⚠️ **Hata Yönetimi**  
  Bağlantı zaman aşımı ve kapalı port durumları için optimize edilmiştir.

- ⚡ **Hafif ve Hızlı Yapı**  
  Standart Python kütüphaneleri kullanıldığı için ekstra kurulum gerektirmez.

---

## 🚀 Kurulum ve Kullanım

Projeyi çalıştırmak için aşağıdaki adımları takip edin.

### 1️⃣ Projeyi Klonlayın

```bash
git clone https://github.com/besteberfint/NetProbe.git
cd NetProbe
```

### 2️⃣ Gereksinimleri Kontrol Edin

NetProbe yalnızca standart Python kütüphanelerini kullandığı için ek bir bağımlılık kurulumu gerektirmez.

Sisteminizde Python 3 kurulu olduğundan emin olun:

```bash
python --version
```

### 3️⃣ Aracı Çalıştırın

#### Temel Kullanım

```bash
python main.py -t 8.8.8.8
```

#### Yardım Menüsünü Görüntüleme

```bash
python main.py --help
```

---

## 🛠️ Teknik Detaylar

NetProbe, Python’un yerleşik `socket` kütüphanesini kullanarak TCP bağlantıları oluşturur.

- Hedef sistem üzerindeki portlara doğrudan bağlantı kurulmaya çalışılır.
- Açık portlar başarılı TCP bağlantıları üzerinden tespit edilir.
- Kapalı portlar ve zaman aşımı durumları exception handling mekanizmasıyla yönetilir.
- Araç, TCP Connect Scan yöntemi kullanır ve Three-Way Handshake sürecini temel alır.

---

## ⚠️ Yasal Uyarı

Bu araç yalnızca eğitim, araştırma ve etik siber güvenlik çalışmaları amacıyla geliştirilmiştir.

Yetkisiz sistemler üzerinde gerçekleştirilecek tarama işlemleri yasal sorumluluk doğurabilir. Geliştirici, kötü amaçlı kullanımlardan sorumlu tutulamaz.

---

## 👨‍💻 Geliştirici

**Beste Berfin TOPALOĞLU**