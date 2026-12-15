(() => {
  "use strict";

  const languageToggle = document.getElementById("language-toggle");
  const labels = Array.from(document.querySelectorAll("[data-zh]"), element => ({
    element, en: element.textContent, zh: element.dataset.zh
  }));
  function setLanguage(zh) {
    document.documentElement.lang = zh ? "zh-CN" : "en";
    for (const label of labels) label.element.textContent = zh ? label.zh : label.en;
  }
  let language = navigator.language;
  try {
    language = localStorage.getItem("pelecanus-language") || language;
  } catch { /* Local files may have no storage. */ }
  setLanguage(language.startsWith("zh"));
  languageToggle.addEventListener("click", () => {
    const zh = document.documentElement.lang === "en";
    setLanguage(zh);
    try {
      localStorage.setItem("pelecanus-language", zh ? "zh" : "en");
    } catch { /* The toggle still works for this page. */ }
  });

  let active;
  function stop() {
    if (!active) return;
    active.frame.remove();
    active.cover.hidden = false;
    active.button.setAttribute("aria-pressed", "false");
    active.button.firstElementChild.hidden = false;
    active.button.lastElementChild.hidden = true;
    active = null;
  }

  for (const card of document.querySelectorAll(".postcard")) {
    const cover = card.querySelector(".scene a");
    const button = card.querySelector(".world-actions button");
    const stills = card.querySelectorAll(".stills button");
    for (const still of stills) {
      still.addEventListener("click", () => {
        if (active?.cover === cover) stop();
        cover.querySelector("img").src = still.querySelector("img").src;
        for (const item of stills) item.setAttribute("aria-pressed", String(item === still));
      });
    }
    button.addEventListener("click", () => {
      const playing = active?.button === button;
      stop();
      if (playing) return;
      const frame = document.createElement("iframe");
      frame.title = cover.getAttribute("aria-label");
      frame.src = cover.href;
      frame.allowFullscreen = true;
      cover.hidden = true;
      cover.after(frame);
      button.setAttribute("aria-pressed", "true");
      button.firstElementChild.hidden = true;
      button.lastElementChild.hidden = false;
      active = { frame, cover, button };
      frame.focus();
    });
  }
  document.documentElement.classList.add("js");
})();
