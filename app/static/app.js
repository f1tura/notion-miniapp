const tg = window.Telegram?.WebApp;
if (tg) { tg.ready(); tg.expand(); }

const statusEl = document.getElementById("status");
const btn = document.getElementById("openNotion");

let NOTION_URL = "";

async function loadConfig() {
  try {
    const res = await fetch("/api/config");
    const cfg = await res.json();
    NOTION_URL = cfg.notion_public_url || "";
    statusEl.textContent = NOTION_URL
      ? "Ссылка загружена. Можно открывать."
      : "В .env не задан NOTION_PUBLIC_URL.";
  } catch (e) {
    statusEl.textContent = "Не удалось загрузить конфиг.";
  }
}

btn.addEventListener("click", () => {
  if (!NOTION_URL) {
    statusEl.textContent = "Ссылка пустая. Проверь NOTION_PUBLIC_URL в .env";
    return;
  }
  if (tg) {
    tg.openLink(NOTION_URL); // откроет в Telegram
  } else {
    window.location.href = NOTION_URL; // локально в браузере
  }
});

loadConfig();
