// بعد از Deploy کردن Backend در Render، آدرس آن را اینجا قرار بده.
// نمونه: https://contact-api-xxxx.onrender.com
const API_URL = "https://YOUR-BACKEND-NAME.onrender.com";

const form = document.getElementById("contactForm");
const button = document.getElementById("submitButton");
const statusBox = document.getElementById("status");

function showStatus(message, type) {
  statusBox.className = type;
  statusBox.textContent = message;
}

function getLocation() {
  return new Promise((resolve, reject) => {
    if (!navigator.geolocation) {
      reject(new Error("مرورگر از موقعیت مکانی پشتیبانی نمی‌کند."));
      return;
    }
    navigator.geolocation.getCurrentPosition(
      p => resolve({
        latitude: p.coords.latitude,
        longitude: p.coords.longitude,
        accuracy: p.coords.accuracy
      }),
      () => reject(new Error("دسترسی به موقعیت مکانی داده نشد.")),
      { enableHighAccuracy: false, timeout: 12000, maximumAge: 60000 }
    );
  });
}

form.addEventListener("submit", async event => {
  event.preventDefault();

  if (API_URL.includes("YOUR-BACKEND-NAME")) {
    showStatus("ابتدا آدرس Backend را در فایل script.js تنظیم کن.", "error");
    return;
  }

  if (document.getElementById("website").value.trim()) return;

  const data = {
    name: document.getElementById("name").value.trim(),
    phone: document.getElementById("phone").value.trim(),
    email: document.getElementById("email").value.trim(),
    telegram: document.getElementById("telegram").value.trim(),
    rubika: document.getElementById("rubika").value.trim(),
    message: document.getElementById("message").value.trim()
  };

  if (!data.message) {
    showStatus("لطفاً متن پیام را وارد کن.", "error");
    return;
  }

  button.disabled = true;
  button.textContent = "در حال ارسال...";
  statusBox.className = "";

  try {
    if (document.getElementById("shareLocation").checked) {
      showStatus("برای ارسال موقعیت، درخواست مرورگر را بررسی کن.", "");
      try {
        data.location = await getLocation();
      } catch {
        showStatus("موقعیت دریافت نشد؛ پیام بدون موقعیت ارسال می‌شود.", "");
      }
    }

    const response = await fetch(`${API_URL}/send`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const result = await response.json();
    if (!response.ok || !result.success) {
      throw new Error(result.error || "ارسال پیام انجام نشد.");
    }

    showStatus("پیامت با موفقیت ارسال شد ❤️", "success");
    form.reset();
  } catch (error) {
    showStatus(error.message || "ارتباط با سرور برقرار نشد. کمی بعد دوباره تلاش کن.", "error");
  } finally {
    button.disabled = false;
    button.innerHTML = 'ارسال پیام <span>➜</span>';
  }
});
