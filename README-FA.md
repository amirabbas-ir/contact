# پروژه Contact

## فایل‌ها
- `index.html`, `style.css`, `script.js`: فرانت‌اند برای GitHub Pages
- `app.py`: بک‌اند Flask برای ارسال پیام به تلگرام
- `requirements.txt`: وابستگی‌های Python

## نکته امنیتی
توکن ربات را هرگز داخل `script.js` یا فایل‌های عمومی GitHub قرار نده. توکن فقط در Environment Variables سرویس Backend قرار می‌گیرد. موقعیت مکانی اختیاری است و فقط پس از انتخاب کاربر و اجازه مرورگر درخواست می‌شود.

## انتشار Frontend در GitHub Pages
1. یک Repository عمومی با نام `Contact` بساز.
2. فایل‌های `index.html`, `style.css`, `script.js` را در ریشه Repository بارگذاری کن.
3. از Settings > Pages، گزینه Deploy from a branch را انتخاب کن.
4. Branch را `main` و Folder را `/ (root)` قرار بده و Save کن.
5. آدرس سایت: `https://amirabbas-ir.github.io/Contact/`

## انتشار Backend در Render
1. همین Repository را به Render متصل کن و یک Web Service بساز.
2. Root Directory را خالی بگذار.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Environment Variables را تنظیم کن:
   - `BOT_TOKEN`: توکن جدید ربات
   - `CHAT_ID`: شناسه چت مقصد
   - `ALLOWED_ORIGIN`: `https://amirabbas-ir.github.io`
6. پس از Deploy، آدرس `onrender.com` سرویس را در ابتدای `script.js` به‌جای `https://YOUR-BACKEND-NAME.onrender.com` قرار بده و فایل را در GitHub به‌روزرسانی کن.

## محدودیت نسخه رایگان
سرویس رایگان Render بعد از ۱۵ دقیقه بی‌استفاده‌بودن خاموش می‌شود و اولین درخواست بعدی ممکن است حدود یک دقیقه برای بیدارشدن زمان ببرد. این سرویس برای پروژه آزمایشی مناسب است، نه سرویس حساس و همیشه‌فعال.
