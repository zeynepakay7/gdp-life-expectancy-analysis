# Ekonomik Refah ve Yaşam Süresi İlişkisi Analizi

Bu proje, "Veri Bilimi'ne Giriş" dersi güz dönemi final projesi olarak hazırlanmıştır. Çalışmanın temel amacı, ülkelerin ekonomik kalkınma seviyeleri ile toplum sağlığı çıktıları arasındaki ilişkiyi deneysel veriler ışığında incelemektir.

## 📌 Proje Hakkında
Çalışma kapsamında, "Kişi Başına Düşen Gayrisafi Yurtiçi Hasıla (GSYİH)" ve "Doğuşta Beklenen Yaşam Süresi" veri setleri kullanılmıştır. Temel hipotez, ekonomik refah artışının sağlık hizmetlerine, hijyen standartlarına ve beslenme kalitesine erişimi kolaylaştırarak beklenen yaşam süresini pozitif yönde etkilediği yönündedir.

## 🛠 Kullanılan Teknolojiler ve Yöntemler
Analiz sürecinde **Python** programlama dili kullanılmıştır:
* **Pandas:** Geniş zaman serisi formatındaki veriler `melt` fonksiyonu ile uzun (long) formata dönüştürülmüş ve ortak anahtarlar üzerinden `merge` işlemi ile birleştirilmiştir. Eksik değerler temizlenmiştir.
* **Matplotlib:** Değişkenler arasındaki korelasyonu göstermek için normal ve logaritmik ölçeklerde saçılım (scatter) grafikleri oluşturulmuştur.

## 📊 Temel Bulgular
1. **Pozitif Korelasyon:** Kişi başına düşen milli gelir arttıkça, beklenen yaşam süresinin de belirgin bir şekilde arttığı görülmüştür.
2. **Azalan Marjinal Fayda (Preston Eğrisi):** Düşük gelir seviyelerinde gelirdeki küçük bir artış yaşam süresinde çok hızlı bir iyileşme sağlarken; yüksek gelir seviyelerinde (40.000$ ve üzeri) gelir artışının yaşam süresine etkisi azalmakta ve yatay bir seyre girmektedir.
3. **Sonuç:** Ekonomik gücün artması yaşam süresini uzatmaktadır; ancak yüksek gelirli bazı ülkelerdeki sapmalar, sağlık politikaları ve sosyal eşitlik gibi faktörlerin de etkili olduğunu göstermektedir.
