# TKGM E-İmza Kurulum Rehberi

Bu proje, TKGM (Tapu ve Kadastro Genel Müdürlüğü) E-İmza kurulum süreçlerini kolaylaştırmak ve bilgilendirmek amacıyla hazırlanmış bir web sayfasıdır.

## 🚀 Demo

Projenin canlı önizlemesine aşağıdaki linkten ulaşabilirsiniz:

**[Canlı Demo Görüntüle](https://erdemalpar.github.io/tkgmEimzaKur/)**

> Not: Demo sayfasının çalışması için GitHub Pages ayarlarının (Settings > Pages) yapılmış olması gerekmektedir.

## 📁 İçerik

- **index.html**: E-imza kurulum adımlarını içeren ana HTML dosyası (Single Page App).

## 🛠️ Kurulum

Bu projeyi yerel ortamınızda görüntülemek için:

1. Repoyu klonlayın:
   ```bash
   git clone https://github.com/erdemalpar/tkgmEimzaKur.git
   ```
2. Proje dizinine girin:
   ```bash
   cd tkgmEimzaKur
   ```

3.  Projeyi başlatmak için aşağıdaki yöntemlerden birini kullanabilirsiniz:

    **Yöntem 1: Doğrudan Açma (MacOS)**
    ```bash
    open index.html
    ```

    **Yöntem 2: Akıllı Kurulum Asistanı (Önerilen)**
    Sistem taraması ve otomatik kontrollerin çalışması için özel sunucuyu başlatın:
    ```bash
    python3 server.py
    ```
    Ardından tarayıcınızda [http://localhost:8000](http://localhost:8000) adresine gidin.

## 🤝 Katkıda Bulunma

1. Forklayın (https://github.com/erdemalpar/tkgmEimzaKur/fork)
2. Branch oluşturun (`git checkout -b ozellik/YeniOzellik`)
3. Değişikliklerinizi commitleyin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'inizi pushlayın (`git push origin ozellik/YeniOzellik`)
5. Pull Request oluşturun
