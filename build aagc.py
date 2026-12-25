import os
import zipfile

os.makedirs("AAGC_App", exist_ok=True)

files = {}

files["manifest.json"] = """{
  "name": "AAGC ERP - Aminullah Ahmadzai Liquified Gas Company",
  "short_name": "AAGC Gas",
  "description": "سیستم جامع مدیریت شرکت گاز مایع امین ‌الله احمدزی (اعتماد، کیفیت، رضایت)",
  "start_url": "index.html",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#050E1D",
  "theme_color": "#0B2545",
  "icons": [
    {
      "src": "https://cdn-icons-png.flaticon.com/512/4206/4206277.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "https://cdn-icons-png.flaticon.com/512/4206/4206277.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ]
}"""

files["sw.js"] = """const CACHE_NAME = 'aagc-enterprise-pwa-v1';
const CACHE_FILES = [
  './',
  './index.html',
  './AAGC_Phase1_VIP_Core.html',
  './AAGC_Phase2_Operations_Sales.html',
  './AAGC_Phase3_HR_Guarantee_Discipline.html',
  './AAGC_Phase4_MasterBots_StealthBackup.html',
  './manifest.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(CACHE_FILES))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((res) => res || fetch(event.request).catch(() => res))
  );
});"""

files["index.html"] = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="theme-color" content="#0B2545" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="AAGC Gas" />
  <link rel="manifest" href="manifest.json" />
  <link rel="apple-touch-icon" href="https://cdn-icons-png.flaticon.com/512/4206/4206277.png" />
  <title>AAGC ENTERPRISE PORTAL | شرکت گاز مایع امین‌ الله احمدزی</title>
  <style>
    :root {
      --navy-dark: #050E1D; --navy: #0B2545; --blue: #134675;
      --gold: #D4AF37; --gold-bright: #F3D06B; --emerald: #10B981;
      --red: #DC2626; --glass: rgba(255, 255, 255, 0.08);
      --glass-border: rgba(212, 175, 55, 0.35);
    }
    * { box-sizing: border-box; font-family: Tahoma, 'Segoe UI', sans-serif; margin: 0; padding: 0; }
    body {
      background: radial-gradient(circle at top right, #134675 0%, #0B2545 45%, #050E1D 100%);
      color: #FFFFFF; min-height: 100vh; display: flex; flex-direction: column; justify-content: space-between;
    }
    #installBanner {
      display: none; background: linear-gradient(90deg, #D4AF37, #F3D06B);
      color: #050E1D; padding: 10px 16px; text-align: center; font-weight: bold; font-size: 0.85rem;
    }
    #installBanner button {
      background: #0B2545; color: #fff; border: none; padding: 6px 14px;
      border-radius: 20px; font-weight: bold; margin-right: 10px; cursor: pointer;
    }
    header {
      background: rgba(5, 14, 29, 0.85); backdrop-filter: blur(12px);
      border-bottom: 3px solid var(--gold); padding: 18px 22px;
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;
    }
    .brand-wrap { display: flex; align-items: center; gap: 14px; }
    .logo-badge {
      width: 56px; height: 56px; border-radius: 14px;
      background: linear-gradient(135deg, var(--gold), #B48A1E);
      color: var(--navy-dark); font-weight: bold; font-size: 1.15rem;
      display: flex; align-items: center; justify-content: center; border: 2px solid #FFF;
    }
    .brand-text h1 { font-size: 1.25rem; color: var(--gold-bright); }
    .brand-text p { font-size: 0.82rem; color: #CBD5E1; margin-top: 2px; }
    .header-info { text-align: left; font-size: 0.8rem; line-height: 1.7; }
    .live-time { color: var(--gold-bright); font-weight: bold; }
    .status-bar {
      background: rgba(0, 0, 0, 0.5); padding: 8px 22px;
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; font-size: 0.78rem;
    }
    .pill { padding: 4px 12px; border-radius: 20px; font-weight: bold; }
    .pill-green { background: rgba(16, 185, 129, 0.2); color: #6EE7B7; border: 1px solid var(--emerald); }
    .pill-gold { background: rgba(212, 175, 55, 0.18); color: var(--gold-bright); border: 1px solid var(--gold); }
    .sos-btn {
      background: linear-gradient(135deg, #EF4444, #B91C1C); color: #fff;
      border: 1.5px solid #FCA5A5; padding: 6px 14px; border-radius: 20px; font-weight: bold; cursor: pointer;
    }
    .container { max-width: 1120px; width: 94%; margin: 24px auto; }
    .hub-intro { text-align: center; margin-bottom: 24px; }
    .grid-4 { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 18px; }
    .glass-card {
      background: var(--glass); backdrop-filter: blur(14px);
      border: 1.5px solid var(--glass-border); border-radius: 18px; padding: 22px 18px;
      display: flex; flex-direction: column; justify-content: space-between; transition: 0.25s;
    }
    .glass-card:hover { transform: translateY(-5px); border-color: var(--gold-bright); }
    .phase-tag {
      background: rgba(212, 175, 55, 0.2); color: var(--gold-bright); border: 1px solid var(--gold);
      padding: 3px 10px; border-radius: 12px; font-size: 0.72rem; font-weight: bold; margin-bottom: 12px; align-self: flex-start;
    }
    .card-icon { font-size: 2.1rem; margin-bottom: 10px; }
    .glass-card h3 { font-size: 1.08rem; color: #fff; margin-bottom: 8px; }
    .glass-card ul { list-style: none; font-size: 0.8rem; color: #CBD5E1; margin-bottom: 18px; line-height: 1.7; }
    .glass-card ul li::before { content: "✦ "; color: var(--gold); }
    .launch-btn {
      display: block; text-align: center; text-decoration: none;
      background: linear-gradient(135deg, var(--gold), #C49B27); color: var(--navy-dark);
      padding: 11px 14px; border-radius: 10px; font-weight: bold; font-size: 0.88rem;
    }
    .summary-strip {
      margin-top: 24px; background: rgba(5, 14, 29, 0.65); border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 14px; padding: 16px 20px; display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; text-align: center;
    }
    .sum-item span { display: block; font-size: 0.75rem; color: #94A3B8; }
    .sum-item strong { display: block; font-size: 1.05rem; color: var(--gold-bright); margin-top: 3px; }
    .social-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 22px; }
    .social-btn {
      text-decoration: none; color: #fff; background: rgba(255,255,255,0.08);
      border: 1px solid rgba(255,255,255,0.22); padding: 7px 14px; border-radius: 20px; font-size: 0.8rem; font-weight: bold;
    }
    footer {
      background: rgba(5, 14, 29, 0.9); border-top: 1px solid rgba(212, 175, 55, 0.3);
      text-align: center; padding: 14px; font-size: 0.78rem; color: #94A3B8;
    }
  </style>
</head>
<body>
  <div>
    <div id="installBanner">
      📲 برای نصب اپلیکیشن رسمی AAGC روی صفحه اصلی گوشی خود کلیک کنید:
      <button id="installBtn">نصب اپلیکیشن (Install)</button>
    </div>
    <header>
      <div class="brand-wrap">
        <div class="logo-badge">AAGC</div>
        <div class="brand-text">
          <h1>شرکت گاز مایع امین‌ الله احمدزی (AAGC)</h1>
          <p>اعتماد، کیفیت، رضایت | پرتال یکپارچه فرماندهی و دسترسی سریع ۴ فاز سیستم</p>
        </div>
      </div>
      <div class="header-info">
        <div id="kabulClock" class="live-time">در حال بارگذاری ساعت کابل...</div>
        <div>شماره‌ های تماس و پشتیبانی: <strong>0780060606 | 0785858553</strong></div>
      </div>
    </header>
    <div class="status-bar">
      <div>
        <span class="pill pill-green">● اپلیکیشن آفلاین و آنلاین آماده به کار</span>
        <span class="pill pill-gold" style="margin-right:6px;">حسابداری پایه: افغانی (AFN)</span>
      </div>
      <button class="sos-btn" onclick="triggerHubSOS()">🚨 آژیر وضعیت اضطراری (SOS)</button>
    </div>
    <div class="container">
      <div class="hub-intro">
        <h2>مرکز انتخاب ماژول‌ ها و فاز های عملیاتی سیستم</h2>
        <p>بخش مورد نظر خود را انتخاب نمایید</p>
      </div>
      <div class="grid-4">
        <div class="glass-card">
          <div>
            <span class="phase-tag">فاز اول • هسته فرماندهی</span>
            <div class="card-icon">👑</div>
            <h3>مدیریت کلان ، نرخ‌ گذاری و امنیت VIP</h3>
            <ul>
              <li>تعیین نرخ خرید و قفل خودکار ۳ نرخ فروش</li>
              <li>قفل خودکار دیتابیس در وقت اذان ۵ گانه</li>
              <li>رادار لحظه‌ ای نقاط خطر و تراز افتتاحیه</li>
              <li>اتاق فرمان فوق‌ محرم رئیس و معاون</li>
            </ul>
          </div>
          <a href="AAGC_Phase1_VIP_Core.html" class="launch-btn">ورود به فاز ۱ (VIP Core)</a>
        </div>
        <div class="glass-card">
          <div>
            <span class="phase-tag">فاز دوم • عملیات و فروش</span>
            <div class="card-icon">🧾</div>
            <h3>صدور ۳ نوع بل ، قرض ۱ ماهه و ناوگان</h3>
            <ul>
              <li>چاپ بل 80mm و A4 لوکس با جای شصت</li>
              <li>قانون قرض ۱ ماهه با تایید و شصت دو طرفه</li>
              <li>خط تصفیه روزانه بین گدام و مدیر مالی</li>
              <li>تخلیه تانکر هینو/مازدا و دریوران بیرونی</li>
            </ul>
          </div>
          <a href="AAGC_Phase2_Operations_Sales.html" class="launch-btn">ورود به فاز ۲ (فروش و مالی)</a>
        </div>
        <div class="glass-card">
          <div>
            <span class="phase-tag">فاز سوم • پرسنل و انضباط</span>
            <div class="card-icon">📜</div>
            <h3>ضمانت‌ نامه قوی ، معاشات و گشت شب</h3>
            <ul>
              <li>ضمانت ‌نامه معتبر پرسنل با شصت شفاف PNG</li>
              <li>حاضری ، معاشات، پیش‌ پرداخت و مصارف</li>
              <li>جدول غذای ۳ وقته و نوبت تمیز کاری</li>
              <li>گشت شبانه با شواهد GPS و افزودن قوانین</li>
            </ul>
          </div>
          <a href="AAGC_Phase3_HR_Guarantee_Discipline.html" class="launch-btn">ورود به فاز ۳ (منابع بشری)</a>
        </div>
        <div class="glass-card">
          <div>
            <span class="phase-tag">فاز چهارم • رباتیک و نظارت</span>
            <div class="card-icon">🤖</div>
            <h3>۲ ربات ماستر ۲۴ ساعته و بکاپ مخفی</h3>
            <ul>
              <li>ربات ماستر حسابداری و ربات سلامت ۳۰ دقیقه‌ای</li>
              <li>ثبت بل خارج از اپ همراه با دلیل اجباری</li>
              <li>کنترل تلگرام، واتساپ، وب‌سایت و گوگل شیت</li>
              <li>بکاپ‌گیری مخفی ۳ مسیره بدون اطلاع کارمند</li>
            </ul>
          </div>
          <a href="AAGC_Phase4_MasterBots_StealthBackup.html" class="launch-btn">ورود به فاز ۴ (ربات‌ ها و بکاپ)</a>
        </div>
      </div>
      <div class="summary-strip">
        <div class="sum-item">
          <span>موجودی فعلی مخازن (LPG)</span>
          <strong id="hubTankStock">40,000 KG</strong>
        </div>
        <div class="sum-item">
          <span>نرخ پرچون قفل‌شده امروز</span>
          <strong id="hubRetailRate">65 AFN</strong>
        </div>
        <div class="sum-item">
          <span>نرخ عمده اول / عمده دوم</span>
          <strong id="hubWholeRates">61.5 / 63.5 AFN</strong>
        </div>
        <div class="sum-item">
          <span>تعداد بل‌ های ثبت ‌شده</span>
          <strong id="hubBillCount">0 بل</strong>
        </div>
      </div>
      <div class="social-row">
        <a href="https://wa.me/93786868282" target="_blank" class="social-btn">💬 واتساپ ریاست (0780060606)</a>
        <a href="https://t.me/AhmadzaiLPG_Bot" target="_blank" class="social-btn">✈️ ربات تلگرام AAGC</a>
        <a href="tel:0785858553" class="social-btn">📞 تماس معاونیت (0785858553)</a>
        <a href="mailto:info.ahmadzailpg@gmail.com" class="social-btn">✉️ ایمیل رسمی شرکت</a>
      </div>
    </div>
  </div>
  <footer>
    کابل، ناحیه ۱۲، سرک عمومی ارزان قیمت، نزدیک سه‌راهی شهرک سلیم کاروان | شرکت گاز مایع امین‌ الله احمدزی (AAGC)
  </footer>
  <script>
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
    }
    let deferredPrompt;
    window.addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault(); deferredPrompt = e;
      document.getElementById('installBanner').style.display = 'block';
    });
    document.getElementById('installBtn').addEventListener('click', async () => {
      if (deferredPrompt) {
        deferredPrompt.prompt(); await deferredPrompt.userChoice;
        deferredPrompt = null; document.getElementById('installBanner').style.display = 'none';
      }
    });
    function updateHubClock() {
      const now = new Date();
      document.getElementById('kabulClock').innerText =
        now.toLocaleDateString('fa-AF', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' }) +
        ' | ساعت کابل: ' + now.toLocaleTimeString('fa-AF');
    }
    setInterval(updateHubClock, 1000); updateHubClock();
    function loadHubStats() {
      const tank = parseFloat(localStorage.getItem('AAGC_TANK_KG') || '40000');
      const rates = JSON.parse(localStorage.getItem('AAGC_PHASE1_RATES') || '{"retail":65,"whole1":61.5,"whole2":63.5}');
      const sales = JSON.parse(localStorage.getItem('AAGC_P2_SALES') || '[]');
      document.getElementById('hubTankStock').innerText = `${tank.toLocaleString()} KG`;
      document.getElementById('hubRetailRate').innerText = `${rates.retail} AFN`;
      document.getElementById('hubWholeRates').innerText = `${rates.whole1} / ${rates.whole2} AFN`;
      document.getElementById('hubBillCount').innerText = `${sales.length} بل`;
    }
    loadHubStats();
    function triggerHubSOS() {
      if (confirm('🚨 آیا مطمئن هستید که میخواهید آژیر وضعیت اضطراری (SOS) را فعال کنید؟')) {
        alert('🚨 هشدار وضعیت اضطراری (SOS) صادر شد! لطفاً فوراً با شماره 0780060606 تماس بگیرید.');
      }
    }
  </script>
</body>
</html>"""

for filename, content in files.items():
    with open(os.path.join("AAGC_App", filename), "w", encoding="utf-8") as f:
        f.write(content)

phase_files = [
    ("AAGC_Phase1_VIP_Core.txt", "AAGC_Phase1_VIP_Core.html"),
    ("AAGC_Phase2_Operations_Sales.txt", "AAGC_Phase2_Operations_Sales.html"),
    ("AAGC_Phase3_HR_Guarantee_Discipline.txt", "AAGC_Phase3_HR_Guarantee_Discipline.html"),
    ("AAGC_Phase4_MasterBots_StealthBackup.txt", "AAGC_Phase4_MasterBots_StealthBackup.html")
]

for src, dst in phase_files:
    if os.path.exists(src):
        with open(src, "r", encoding="utf-8") as f_in:
            with open(os.path.join("AAGC_App", dst), "w", encoding="utf-8") as f_out:
                f_out.write(f_in.read())

with zipfile.ZipFile("AAGC_App_Netlify.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, filenames in os.walk("AAGC_App"):
        for fname in filenames:
            full_path = os.path.join(root, fname)
            zf.write(full_path, arcname=fname)

print("✅ پوشه AAGC_App و فایل فشرده AAGC_App_Netlify.zip با موفقیت ساخته شدند!")
