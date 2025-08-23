<div align="center">
  <h1>🔐 أداة تشفير DES العصرية (DES Cipher Web App) 🔐</h1>
  <p>تطبيق ويب متكامل لتشفير وفك تشفير البيانات باستخدام خوارزمية <b>DES</b> بواجهة عربية عصرية وسهلة الاستخدام.</p>
</div>

---

## 🚀 نظرة سريعة

تطبيق ويب يتيح لك تشفير وفك تشفير النصوص باستخدام خوارزمية DES الشهيرة، مع دعم أوضاع التشفير (ECB, CBC) وطرق الحشو المختلفة، وواجهة رسومية تفاعلية بالكامل باللغة العربية.

---

## ✨ الميزات الرئيسية

- 🔒 **تشفير وفك تشفير آمن**: استخدم خوارزمية DES مع خيارات متعددة (ECB/CBC) وطرق حشو مرنة.
- 🖥️ **واجهة رسومية عصرية**: تصميم زجاجي حديث مع دعم الوضع الليلي وتوافق كامل مع الأجهزة.
- 🧑‍💻 **سهولة الاستخدام**: خطوات واضحة، تنبيهات فورية، وشرح مفصل لكل إعداد.
- 📷 **صور توضيحية**: لقطات شاشة لكل صفحة رئيسية في التطبيق.
- 🌐 **تطبيق ويب خفيف**: لا يحتاج تثبيت برامج معقدة، فقط Python وFlask.

---

## 🖼️ لقطات من التطبيق

| الصفحة الرئيسية | صفحة التشفير | صفحة فك التشفير | شرح الاستخدام |
|:--------------:|:------------:|:---------------:|:-------------:|
| ![Home](Screenshots/HomePage.png) | ![Encrypt](Screenshots/EncryptPage.png) | ![Decrypt](Screenshots/DecryptPage.png) | ![HowToUse](Screenshots/HowToUsePage.png) |

---

## 🛠️ التقنيات المستخدمة

- <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" height="20"> **Python 3**
- <img src="https://img.shields.io/badge/Flask-000?style=flat&logo=flask&logoColor=white" height="20"> **Flask** (تطبيق ويب)
- <img src="https://img.shields.io/badge/TailwindCSS-38B2AC?style=flat&logo=tailwind-css&logoColor=white" height="20"> **Tailwind CSS** (تصميم عصري)
- <img src="https://img.shields.io/badge/Font%20Awesome-528DD7?style=flat&logo=font-awesome&logoColor=white" height="20"> **Font Awesome** (أيقونات)
- **HTML5, CSS3, JavaScript**

---

## 📦 طريقة التنصيب والتشغيل

```bash
# 1. استنسخ المشروع
git clone https://github.com/mohmdmamri/DES_Cipher.git
cd DES_Cipher

# 2. أنشئ بيئة افتراضية (اختياري لكن مستحسن)
python -m venv venv
venv\Scripts\activate  # على ويندوز
# أو
source venv/bin/activate  # على لينكس/ماك

# 3. ثبّت المتطلبات
pip install -r requirements.txt

# 4. شغّل التطبيق
python app.py
# أو لتشغيله على خادم إنتاج:
gunicorn app:app
```

---

## 📝 طريقة الاستخدام

1. انتقل إلى <b>الصفحة الرئيسية</b>.
2. اختر "تشفير" أو "فك التشفير" من القائمة.
3. أدخل الإعدادات المطلوبة (المفتاح، الوضع، الحشو، إلخ).
4. أدخل النص أو البيانات.
5. اضغط على زر التنفيذ وستظهر النتائج مباشرة (Hex, Base64).
6. يمكنك مراجعة صفحة "شرح الخوارزمية" لفهم كل إعداد بالتفصيل.

---

## ℹ️ ملاحظات هامة

- يجب أن يكون المفتاح 8 بايت بالضبط.
- في وضع CBC يجب إدخال IV بطول 8 بايت.
- التطبيق لأغراض تعليمية وأمنية، لا تستخدمه لحماية بيانات حساسة في الإنتاج.

---

## 👨‍💻 المطور

Mohammed Al-Maamari
[GitHub](https://github.com/mohmdmamri)

---

<div align="center">
  <b>🔐 بالتوفيق في تشفير بياناتك! 🔐</b>
</div>