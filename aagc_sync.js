const AAGC_SHEET_URL = "https://script.google.com/macros/s/AKfycbwUzTyYsxj9pMJZ_5Gpb04ghWV1AH6PJlFLNVi-3MxQyM0ZwRjL1gmlAaYtRQ_VOjbulQ/exec";

(function() {
  let syncQueue = JSON.parse(localStorage.getItem("AAGC_OFFLINE_SYNC_QUEUE") || "[]");

  // ره گیری خودکار تمام ذخیره ‌سازی‌ های سیستم (بل ، قرض ، تانکر ، گشت شب ، مصارف و...)
  const originalSetItem = localStorage.setItem;
  localStorage.setItem = function(key, value) {
    originalSetItem.apply(this, arguments);
    if (key.startsWith("AAGC_") && key !== "AAGC_OFFLINE_SYNC_QUEUE" && !key.includes("LAST_SYNC")) {
      try {
        const parsed = JSON.parse(value);
        const latestItem = Array.isArray(parsed) ? parsed[0] : parsed;
        if (latestItem) {
          queueForExcel({
            sheet: key.replace("AAGC_", ""),
            id: latestItem.serial || latestItem.id || ("REC-" + Date.now()),
            module: key,
            emp: latestItem.emp || latestItem.code || "SYSTEM",
            title: latestItem.cust || latestItem.name || latestItem.desc || key,
            amount: latestItem.total || latestItem.amount || latestItem.kg || 0,
            currency: latestItem.curr || "AFN",
            payload: latestItem
          });
        }
      } catch (e) {}
    }
  };

  function queueForExcel(record) {
    syncQueue.push(record);
    originalSetItem.call(localStorage, "AAGC_OFFLINE_SYNC_QUEUE", JSON.stringify(syncQueue));
    processSyncQueue();
  }

  async function processSyncQueue() {
    if (!navigator.onLine || syncQueue.length === 0 || !AAGC_SHEET_URL.startsWith("https")) return;
    const itemToSend = syncQueue[0];
    try {
      await fetch(AAGC_SHEET_URL, {
        method: "POST",
        mode: "no-cors",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(itemToSend)
      });
      syncQueue.shift();
      originalSetItem.call(localStorage, "AAGC_OFFLINE_SYNC_QUEUE", JSON.stringify(syncQueue));
      if (syncQueue.length > 0) setTimeout(processSyncQueue, 1500);
    } catch (err) {
      // در صورت قطعی ناگهانی اینترنت ، در صف باقی میماند
    }
  }

  // بررسی خودکار هر ۱۰ ثانیه و به محض اتصال مجدد اینترنت
  window.addEventListener("online", processSyncQueue);
  setInterval(processSyncQueue, 10000);
})();
