// لینک Web App گوگل شیت خود را در خط پایین قرار دهید:
const AAGC_SHEET_URL = "https://script.google.com/macros/s/AKfycbwUzTyYsxj9pMJZ_5Gpb04ghWV1AH6PJlFLNVi-3MxQyM0ZwRjL1gmlAaYtRQ_VOjbulQ/exec";

(function() {
  let syncQueue = JSON.parse(localStorage.getItem("AAGC_OFFLINE_SYNC_QUEUE") || "[]");

  // رهگیری خودکار تمام عملیات‌ها (بل، قرض، تخلیه تانکر، گشت شبانه، مصارف و...)
  const originalSetItem = localStorage.setItem;
  localStorage.setItem = function(key, value) {
    originalSetItem.apply(this, arguments);
    if (key.startsWith("AAGC_") && key !== "AAGC_OFFLINE_SYNC_QUEUE" && !key.includes("LAST_SYNC")) {
      try {
        const parsed = JSON.parse(value);
        const latest = Array.isArray(parsed) ? parsed[0] : parsed;
        if (latest && typeof latest === "object") {
          const record = {
            sheet: key.replace("AAGC_", ""),
            id: latest.serial || latest.id || ("REC-" + Date.now()),
            module: key,
            emp: latest.emp || latest.code || "SYSTEM",
            title: latest.cust || latest.name || latest.desc || latest.plate || key,
            amount: latest.total || latest.amount || latest.kg || 0,
            currency: latest.curr || "AFN",
            payload: latest,
            timestamp: new Date().toLocaleString("fa-AF")
          };
          enqueueSync(record);
        }
      } catch (e) {}
    }
  };

  function enqueueSync(record) {
    syncQueue.push(record);
    originalSetItem.call(localStorage, "AAGC_OFFLINE_SYNC_QUEUE", JSON.stringify(syncQueue));
    registerBackgroundSync();
    processAllQueues();
  }

  function registerBackgroundSync() {
    if ("serviceWorker" in navigator && "SyncManager" in window) {
      navigator.serviceWorker.ready.then((sw) => {
        sw.sync.register("aagc-offline-sync").catch(() => {});
      });
    }
  }

  async function processAllQueues() {
    if (!navigator.onLine || syncQueue.length === 0) return;
    const item = syncQueue[0];

    try {
      // ۱. ارسال به فایل اکسل گوگل شیت (Ahmadzai_LPG_Master_Database_FINAL)
      if (AAGC_SHEET_URL && AAGC_SHEET_URL.startsWith("https")) {
        await fetch(AAGC_SHEET_URL, {
          method: "POST",
          mode: "no-cors",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(item)
        });
      }

      // ۲. ارسال همزمان بکاپ و گزارش به ربات تلگرام (در صورت تنظیم بودن توکن)
      const tgToken = localStorage.getItem("AAGC_TG_TOKEN") || localStorage.getItem("cfg_tg_token");
      const tgChat = localStorage.getItem("AAGC_TG_CHAT") || localStorage.getItem("cfg_tg_chat");
      if (tgToken && tgChat) {
        const msg = `🔄 *همگام‌سازی خودکار AAGC*\n` +
                    `📂 بخش: \`${item.sheet}\`\n` +
                    `🔢 کد: \`${item.id}\`\n` +
                    `👤 ثبت‌کننده: ${item.emp}\n` +
                    `📝 شرح: ${item.title}\n` +
                    `💰 مقدار/مبلغ: *${item.amount} ${item.currency}*\n` +
                    `⏰ زمان: ${item.timestamp}`;
        await fetch(`https://telegram.org{tgToken}/sendMessage`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ chat_id: tgChat, text: msg, parse_mode: "Markdown" })
        });
      }

      // حذف از صف انتظار پس از ارسال موفق
      syncQueue.shift();
      originalSetItem.call(localStorage, "AAGC_OFFLINE_SYNC_QUEUE", JSON.stringify(syncQueue));
      if (syncQueue.length > 0) setTimeout(processAllQueues, 1200);
    } catch (err) {
      // اگر اینترنت قطع شد، داده در صف امن گوشی باقی می‌ماند
    }
  }

  // گوش دادن به پیام Service Worker و اتصال مجدد اینترنت
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.addEventListener("message", (event) => {
      if (event.data && event.data.type === "TRIGGER_SYNC") processAllQueues();
    });
  }
  window.addEventListener("online", processAllQueues);
  setInterval(processAllQueues, 8000);
})();

// تابع کمکی سراسری برای ارسال مستقیم به واتساپ از تمام صفحات
window.sendAAGCWhatsApp = function(phone, text) {
  const cleanPhone = (phone || "0785858553").replace(/\D/g, "").replace(/^0/, "93");
  window.open(`https://wa.me{cleanPhone}?text=${encodeURIComponent(text)}`, "_blank");
};
