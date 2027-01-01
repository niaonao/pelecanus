(() => {
  "use strict";

  const get = id => document.getElementById(id);
  const workGrid = get("work-grid");
  const search = get("work-search");
  const familyFilter = get("family-filter");
  const sort = get("work-sort");
  const tray = document.querySelector(".compare-tray");
  const pagination = document.querySelector(".pagination");
  const panelTemplate = get("panel-template");
  const comparePair = get("compare-pair");
  const compareGrid = get("compare-grid");
  const comparePlayback = get("play-comparison");
  const pickers = [get("compare-first"), get("compare-second")];
  const example = get("example-comparison");
  const previewToggle = get("preview-toggle");
  const narrowScreen = matchMedia("(max-width: 640px)");
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const pageSize = 12;
  const byModel = new Intl.Collator("en", { numeric: true, sensitivity: "base" });
  const english = new WeakMap();

  const copy = {
    en: {
      title: "Pelecanus — AI × Three.js Gallery",
      description: "Explore how AI models build a pelican on a bicycle in Three.js. Play the scenes, compare two rides, and inspect the prompts and source.",
      results: (start, end, count) => count ? start + "–" + end + " of " + count + " works" : "0 works",
      page: (current, pages) => "Page " + current + " of " + pages,
      selection: count => count + " / 2 selected",
      add: "+ Compare", remove: "✓ Selected",
      run: "Run both scenes", stop: "Stop both scenes",
      promptCopied: "Copied", promptSelected: "Selected · copy manually",
      interact: "Play here", play: "Play scene", exitInteraction: "Stop",
      loading: "Loading 3D…", unavailable: "Live preview unavailable",
      unknown: "Unrecorded", copied: "Link copied", copyHint: "Select and copy the link below."
    },
    zh: {
      title: "Pelecanus — AI × Three.js 交互画廊",
      description: "在《鹈鹕邮差》中接过车把，改变故事走向。回到鹈鹕骑行 3D 画廊，对照不同模型的作品。",
      results: (start, end, count) => count ? "第 " + start + "–" + end + " 件，共 " + count + " 件" : "0 件作品",
      page: (current, pages) => "第 " + current + " / " + pages + " 页",
      selection: count => "已选 " + count + " / 2 件",
      add: "+ 加入对照", remove: "✓ 已选择",
      run: "运行两个场景", stop: "停止运行",
      promptCopied: "已复制", promptSelected: "已选中，请手动复制",
      interact: "试玩", play: "进入场景", exitInteraction: "退出试玩",
      loading: "正在加载 3D…", unavailable: "实时预览加载失败",
      unknown: "未记录", copied: "链接已复制", copyHint: "请选择并复制下方链接。"
    }
  };

  function normalize(value) {
    // Keep model versions such as 5.5 together as a single search term.
    return value.normalize("NFKC").toLowerCase().replace(/[^\p{L}\p{N}.]+/gu, " ").trim();
  }

  const works = Array.from(workGrid.children, card => {
    const { id, family, tool, effort } = card.dataset;
    const model = card.querySelector(".work-model").textContent;
    const title = card.querySelector(".work-title").textContent;
    const path = card.querySelector(".work-open").getAttribute("href");
    const preview = card.querySelector(".work-cover").firstElementChild;
    const addedOn = card.querySelector("time")?.dateTime || "";
    const duration = card.querySelector(".work-duration");
    const durationLabels = { en: duration?.textContent || "", zh: duration?.dataset.zh || "" };
    const button = card.querySelector(".add-work");
    const label = [model, effort, tool].filter(Boolean).join(" · ");
    const terms = normalize([model, title, family, tool, effort].join(" "));
    return { id, family, tool, effort, model, title, path, preview, addedOn, durationLabels, card, button, label, terms };
  });
  const worksById = new Map(works.map(work => [work.id, work]));

  function fromUrl(url) {
    const ids = url.searchParams.get("compare")?.split(",") || [];
    return [...new Set(ids.filter(id => worksById.has(id)))].slice(0, 2);
  }

  let selected = fromUrl(new URL(location.href));
  let page = 1;
  let language = "en";
  let autoplay = false;
  let interactive = null;
  let comparisonVisible = false;
  let comparisonOverride = null;
  let comparisonPreviews = [];

  function createPreview(stage, path, title) {
    const message = document.createElement("p");
    message.className = "preview-message";
    message.hidden = true;
    stage.append(message);
    return { stage, path, title, message, frame: null, failed: false };
  }

  const previews = Array.from(document.querySelectorAll(".preview-stage"), stage => {
    const cover = stage.querySelector("a");
    const button = stage.closest(".featured, .work-card").querySelector(".preview-interact");
    const preview = createPreview(stage, cover.getAttribute("href"), cover.getAttribute("aria-label"));
    return { ...preview, cover, button, ratio: 0 };
  });
  const spotlight = document.querySelector(".spotlight");
  const shots = spotlight.querySelectorAll(".featured-cover img");
  const controls = spotlight.querySelector(".shot-controls");
  let shotIndex = 0;

  function showStill(index) {
    shotIndex = (index + shots.length) % shots.length;
    shots.forEach((shot, i) => { shot.hidden = i !== shotIndex; });
    controls.querySelector(".shot-index").textContent = String(shotIndex + 1).padStart(2, "0");
    controls.style.setProperty("--progress", (shotIndex + 1) / shots.length);
  }

  controls.hidden = shots.length < 2;
  controls.querySelectorAll("button").forEach((button, i) => {
    button.addEventListener("click", () => showStill(shotIndex + (i ? 1 : -1)));
  });
  showStill(0);

  const previewByStage = new Map(previews.map(preview => [preview.stage, preview]));
  const viewportObserver = new IntersectionObserver(entries => {
    for (const entry of entries) {
      const preview = previewByStage.get(entry.target);
      preview.ratio = entry.intersectionRatio;
      if (!entry.isIntersecting) {
        preview.failed = false;
        if (interactive === preview) interactive = null;
      }
    }
    syncPreviews();
  }, { threshold: [0, .35] });

  const comparisonObserver = new IntersectionObserver(([entry]) => {
    comparisonVisible = entry.isIntersecting;
    syncPreviews();
  });

  function mountPreview(preview) {
    const frame = document.createElement("iframe");
    frame.src = preview.path;
    frame.title = preview.title;
    frame.allowFullscreen = true;
    frame.className = "scene-frame";
    frame.allow = "autoplay 'none'";
    preview.frame = frame;
    let sceneObserver;
    const timeout = setTimeout(() => {
      stopPreview(preview);
      preview.failed = true;
      if (interactive === preview) interactive = null;
      syncPreviews();
    }, 16000);

    preview.cancelLoading = () => {
      clearTimeout(timeout);
      sceneObserver?.disconnect();
    };

    frame.addEventListener("load", () => {
      if (frame !== preview.frame) return;
      const scene = frame.contentDocument;
      function show() {
        preview.cancelLoading();
        preview.stage.classList.add("scene-ready");
        syncPreviews();
        if (interactive === preview && document.activeElement === preview.button) frame.focus();
      }

      // Local file frames may have opaque origins. Their load event is still available.
      if (!scene || scene.querySelector("canvas")) {
        show();
      } else {
        sceneObserver = new MutationObserver(() => {
          if (scene.querySelector("canvas")) show();
        });
        sceneObserver.observe(scene.documentElement, { childList: true, subtree: true });
      }
    }, { once: true });
    preview.stage.append(frame);
  }

  function stopPreview(preview) {
    if (!preview.frame) return;
    preview.cancelLoading();
    preview.frame.remove();
    preview.frame = null;
    preview.stage.classList.remove("scene-ready");
  }

  function updatePreview(preview, wanted, active) {
    if (wanted && !preview.failed && !preview.frame) mountPreview(preview);
    const loading = preview.frame && !preview.stage.classList.contains("scene-ready");
    preview.stage.classList.toggle("scene-interactive", active);
    if (preview.frame) preview.frame.tabIndex = active && !loading ? 0 : -1;
    preview.message.hidden = !loading && !preview.failed;
    if (loading || preview.failed) {
      preview.message.textContent = preview.failed ? copy[language].unavailable : copy[language].loading;
    }
  }

  function comparisonPlaying() {
    return comparisonPreviews.length > 0 && comparisonVisible &&
      !interactive && !document.hidden && (comparisonOverride ?? autoplay);
  }

  function syncPreviews() {
    if (document.hidden || interactive?.stage.closest("[hidden]")) interactive = null;
    const playing = comparisonPlaying();
    if (!playing) comparisonPreviews.forEach(stopPreview);
    const limit = autoplay && !playing && !document.hidden ? (narrowScreen.matches ? 1 : 3) : 0;
    const wanted = new Set(interactive ? [interactive] : []);
    for (const preview of previews) {
      if (wanted.size >= limit) break;
      if (!spotlight.contains(preview.stage) && preview.ratio >= .35 && !preview.failed && !preview.stage.closest("[hidden]")) wanted.add(preview);
    }
    for (const preview of previews) {
      if (!wanted.has(preview)) stopPreview(preview);
    }

    const words = copy[language];
    previewToggle.setAttribute("aria-checked", String(autoplay));
    comparePlayback.textContent = playing ? words.stop : words.run;
    for (const preview of comparisonPreviews) updatePreview(preview, playing, playing);
    for (const preview of previews) {
      const active = interactive === preview;
      updatePreview(preview, wanted.has(preview), active);
      preview.button.toggleAttribute("data-active", active);
      const play = spotlight.contains(preview.stage) ? words.play : words.interact;
      preview.button.textContent = active ? words.exitInteraction : play;
      preview.cover.setAttribute("aria-label", preview.button.textContent + " · " + preview.title);
    }
  }

  function toggleInteraction(preview) {
    preview.failed = false;
    interactive = interactive === preview ? null : preview;
    syncPreviews();
  }

  function storedLanguage() {
    try {
      const saved = localStorage.getItem("pelecanus-language");
      if (saved === "en" || saved === "zh") return saved;
    } catch {
      // Storage can be unavailable when opening a local file.
    }
    return navigator.language.toLowerCase().startsWith("zh") ? "zh" : "en";
  }

  function localize(root) {
    for (const [attribute, target] of [["data-zh", "textContent"], ["data-zh-label", "aria-label"], ["data-zh-placeholder", "placeholder"], ["data-zh-alt", "alt"]]) {
      root.querySelectorAll("[" + attribute + "]").forEach(element => {
        const original = english.get(element) || {};
        const isText = target === "textContent";
        if (!(target in original)) {
          original[target] = isText ? element.textContent : element.getAttribute(target);
          english.set(element, original);
        }
        const value = language === "zh" ? element.getAttribute(attribute) : original[target];
        if (isText) element.textContent = value;
        else element.setAttribute(target, value);
      });
    }
  }

  function renderResults() {
    const terms = normalize(search.value).split(" ").filter(Boolean);
    const ordered = sort.value === "name"
      ? [...works].sort((a, b) => byModel.compare(a.model, b.model))
      : works;
    const matches = ordered.filter(work =>
      (!familyFilter.value || work.family === familyFilter.value) &&
      terms.every(term => work.terms.includes(term))
    );

    const pages = Math.max(1, Math.ceil(matches.length / pageSize));
    page = Math.min(page, pages);
    const start = (page - 1) * pageSize;
    const visible = new Set(matches.slice(start, start + pageSize));
    if (ordered.some((work, i) => work.card !== workGrid.children[i])) {
      const galleryPreviews = previews.filter(preview => workGrid.contains(preview.stage));
      for (const preview of galleryPreviews) {
        if (interactive === preview) interactive = null;
        stopPreview(preview);
        preview.ratio = 0;
        viewportObserver.unobserve(preview.stage);
      }
      for (const work of ordered) workGrid.append(work.card);
      for (const preview of galleryPreviews) viewportObserver.observe(preview.stage);
    }
    for (const work of ordered) work.card.hidden = !visible.has(work);
    const words = copy[language];
    get("results-status").textContent = words.results(start + 1, start + visible.size, matches.length);
    get("empty-results").hidden = matches.length > 0;
    pagination.hidden = pages === 1;
    get("prev-page").disabled = page === 1;
    get("next-page").disabled = page === pages;
    get("page-status").textContent = words.page(page, pages);
    syncPreviews();
  }

  function updateSelectionControls() {
    const words = copy[language];
    pickers.forEach((picker, index) => {
      picker.value = selected[index] || "";
      picker.disabled = index === 1 && !selected.length;
      for (const option of picker.options) {
        option.disabled = !option.value || option.value === selected[1 - index];
      }
    });
    for (const { id, button, label } of works) {
      const active = selected.includes(id);
      button.textContent = active ? words.remove : words.add;
      button.setAttribute("aria-label", button.textContent + " · " + label);
      button.setAttribute("aria-pressed", String(active));
      button.disabled = !active && selected.length === 2;
    }
    tray.hidden = selected.length === 0;
    get("tray-status").textContent = words.selection(selected.length);
    get("tray-names").textContent = selected.map(id => worksById.get(id).label).join(" / ");
    get("tray-open").hidden = selected.length < 2;
  }

  function renderComparison() {
    comparisonPreviews.forEach(stopPreview);
    comparisonPreviews = [];
    comparisonOverride = null;
    const full = selected.length === 2;
    get("compare-empty").hidden = full;
    comparePair.hidden = !full;
    get("share-field").hidden = true;
    get("share-status").textContent = "";
    compareGrid.replaceChildren();
    if (full) {
      for (const id of selected) {
        const work = worksById.get(id);
        const panel = panelTemplate.content.cloneNode(true);
        panel.querySelector(".panel-model").textContent = work.model;
        panel.querySelector(".panel-title").textContent = work.title;
        panel.querySelector(".panel-tool").textContent = work.tool || copy[language].unknown;
        panel.querySelector(".panel-effort").textContent = work.effort || copy[language].unknown;
        const duration = panel.querySelector(".panel-duration");
        duration.textContent = work.durationLabels.en;
        duration.dataset.zh = work.durationLabels.zh;
        panel.querySelector(".panel-date").textContent = work.addedOn || copy[language].unknown;
        panel.querySelector(".panel-open").href = work.path;
        const view = panel.querySelector(".compare-view");
        const cover = work.preview.cloneNode(true);
        if (cover.matches("img")) cover.alt = work.title;
        else english.set(cover, english.get(work.preview));
        view.append(cover);
        comparisonPreviews.push(createPreview(view, work.path, work.label + " — " + work.title));
        localize(panel);
        compareGrid.append(panel);
      }
    }
    updateSelectionControls();
    syncPreviews();
  }

  function selectionUrl(base = location.href) {
    const url = new URL(base);
    if (selected.length) url.searchParams.set("compare", selected.join(","));
    else url.searchParams.delete("compare");
    return url;
  }

  function setSelection(ids) {
    selected = ids;
    const url = selectionUrl();
    try {
      history.replaceState(null, "", url);
    } catch {
      // Some browsers restrict history changes for file URLs.
    }
    renderComparison();
  }

  function jumpToComparison(event) {
    event.preventDefault();
    interactive = null;
    syncPreviews();
    if (location.hash !== "#worlds") location.hash = "worlds";
    get("worlds").scrollIntoView();
    get("worlds-title").focus({ preventScroll: true });
  }

  function setLanguage(value) {
    language = value;
    document.documentElement.lang = value === "zh" ? "zh-CN" : "en";
    document.title = copy[value].title;
    document.querySelector('meta[name="description"]').content = copy[value].description;
    const toggle = get("language-toggle");
    toggle.textContent = value === "zh" ? "EN" : "中文";
    toggle.setAttribute("aria-label", value === "zh" ? "Switch to English" : "切换到中文");
    localize(document);
    Array.from(compareGrid.children).forEach((panel, i) => {
      const work = worksById.get(selected[i]);
      panel.querySelector(".panel-tool").textContent = work.tool || copy[value].unknown;
      panel.querySelector(".panel-effort").textContent = work.effort || copy[value].unknown;
      panel.querySelector(".panel-date").textContent = work.addedOn || copy[value].unknown;
    });
    get("share-status").textContent = get("share-field").hidden ? "" : copy[value].copyHint;
    renderResults();
    updateSelectionControls();
  }

  for (const [control, event] of [[search, "input"], [familyFilter, "change"], [sort, "change"]]) {
    control.addEventListener(event, () => {
      page = 1;
      renderResults();
    });
  }

  get("reset-filters").addEventListener("click", () => {
    search.value = "";
    familyFilter.value = "";
    sort.value = "recent";
    page = 1;
    renderResults();
    search.focus();
  });

  for (const [id, direction] of [["prev-page", -1], ["next-page", 1]]) {
    get(id).addEventListener("click", () => {
      page += direction;
      renderResults();
      get("gallery-title").focus();
    });
  }

  const choices = [...works].sort((a, b) => byModel.compare(a.label, b.label));
  pickers.forEach((picker, index) => {
    for (const work of choices) {
      picker.add(new Option(work.label + " — " + work.title, work.id));
    }
    picker.addEventListener("change", () => {
      const ids = [...selected];
      ids[index] = picker.value;
      setSelection(ids);
    });
  });

  workGrid.addEventListener("click", event => {
    const button = event.target.closest(".add-work");
    if (!button) return;
    const id = button.closest(".work-card").dataset.id;
    if (selected.includes(id)) setSelection(selected.filter(value => value !== id));
    else if (selected.length < 2) setSelection([...selected, id]);
  });
  get("clear-selection").addEventListener("click", () => {
    setSelection([]);
    const focused = workGrid.querySelector(".work-card:not([hidden]) .add-work");
    (focused || search).focus({ preventScroll: true });
  });
  get("tray-open").addEventListener("click", jumpToComparison);
  example.addEventListener("click", event => {
    setSelection(fromUrl(new URL(example.href)));
    jumpToComparison(event);
  });
  comparePlayback.addEventListener("click", () => {
    comparisonOverride = !comparisonPlaying();
    if (comparisonOverride) {
      interactive = null;
      for (const preview of comparisonPreviews) preview.failed = false;
    }
    syncPreviews();
  });

  previewToggle.addEventListener("click", () => {
    autoplay = !autoplay;
    if (!autoplay && comparisonOverride === true) comparisonOverride = null;
    syncPreviews();
  });
  reducedMotion.addEventListener("change", event => {
    if (event.matches) autoplay = false;
    syncPreviews();
  });
  document.addEventListener("visibilitychange", syncPreviews);
  narrowScreen.addEventListener("change", syncPreviews);
  comparisonObserver.observe(comparePair);
  for (const preview of previews) {
    viewportObserver.observe(preview.stage);
    preview.button.addEventListener("click", () => toggleInteraction(preview));
    preview.cover.addEventListener("click", event => {
      if (event.shiftKey || event.ctrlKey || event.metaKey || event.altKey) return;
      event.preventDefault();
      toggleInteraction(preview);
      preview.button.focus({ preventScroll: true });
    });
  }

  for (const button of document.querySelectorAll(".copy-prompt")) {
    let reset;
    button.addEventListener("click", async () => {
      const prompt = button.parentElement.nextElementSibling;
      try {
        await navigator.clipboard.writeText(prompt.textContent);
        button.textContent = copy[language].promptCopied;
      } catch {
        window.getSelection().selectAllChildren(prompt);
        button.textContent = copy[language].promptSelected;
      }
      clearTimeout(reset);
      reset = setTimeout(() => {
        button.textContent = language === "zh" ? button.dataset.zh : english.get(button).textContent;
      }, 2200);
    });
  }

  get("copy-comparison").addEventListener("click", async () => {
    const base = location.protocol === "file:" ? document.querySelector('link[rel="canonical"]').href : location.href;
    const url = selectionUrl(base);
    url.hash = "worlds";
    try {
      await navigator.clipboard.writeText(url.href);
      get("share-status").textContent = copy[language].copied;
    } catch {
      get("share-status").textContent = copy[language].copyHint;
      get("share-field").hidden = false;
      const input = get("share-url");
      input.value = url.href;
      input.focus();
      input.select();
    }
  });

  window.addEventListener("popstate", () => {
    const ids = fromUrl(new URL(location.href));
    if (ids.join() !== selected.join()) {
      selected = ids;
      renderComparison();
    }
  });

  get("language-toggle").addEventListener("click", () => {
    setLanguage(language === "zh" ? "en" : "zh");
    try {
      localStorage.setItem("pelecanus-language", language);
    } catch {
      // The language still changes for the current page.
    }
  });

  setLanguage(storedLanguage());
  renderComparison();
  document.documentElement.classList.add("js");
})();

