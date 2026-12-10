(() => {
  const home = document.body.dataset.home || "index.html";
  const searchInput = document.querySelector("#search-input");
  const params = new URLSearchParams(window.location.search);

  if (searchInput && params.get("focus") === "1") {
    searchInput.focus();
  }

  document.addEventListener("keydown", (event) => {
    if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey) {
      return;
    }

    const target = event.target;
    const isTyping =
      target instanceof HTMLElement &&
      (target.matches("input, textarea, select") || target.isContentEditable);

    if (isTyping) {
      return;
    }

    event.preventDefault();

    if (searchInput) {
      searchInput.focus();
      searchInput.select();
    } else {
      window.location.assign(`${home}?focus=1`);
    }
  });

  const copyText = async (text) => {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return;
    }

    const textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.select();

    const copied = document.execCommand("copy");
    textarea.remove();

    if (!copied) {
      throw new Error("copy failed");
    }
  };

  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const block = button.closest(".code-block");
      const code = block?.querySelector("code");
      const label = button.querySelector("span");

      if (!code || !label) {
        return;
      }

      try {
        await copyText(code.textContent);
        button.classList.add("is-copied");
        label.textContent = "已复制";
      } catch {
        button.classList.add("is-error");
        label.textContent = "复制失败";
      }

      window.setTimeout(() => {
        button.classList.remove("is-copied", "is-error");
        label.textContent = "复制代码";
      }, 1600);
    });
  });

  if (!searchInput) {
    return;
  }

  const cards = Array.from(document.querySelectorAll(".entry-card"));
  const emptyState = document.querySelector("#static-empty");
  const countPill = document.querySelector(".count-pill");
  const sortNote = document.querySelector(".sort-note");
  const clearLink = document.querySelector("#clear-filters");
  const browseNote = document.querySelector(".browse-note");
  const resultTitle = document.querySelector("#result-title");

  let category = params.get("category") || "全部";
  let kind = params.get("kind") || "全部";
  let query = params.get("q") || searchInput.value.trim();

  searchInput.value = query;

  const valueFromLink = (link) => {
    const url = new URL(link.href, window.location.href);
    return url.searchParams.get("category") || url.searchParams.get("kind") || "全部";
  };

  const updateActive = () => {
    document.querySelectorAll(".cat-link").forEach((link) => {
      link.classList.toggle(
        "is-active",
        (new URL(link.href, window.location.href).searchParams.get("category") || "全部") === category
      );
    });
    document.querySelectorAll(".kind-chip").forEach((link) => {
      link.classList.toggle(
        "is-active",
        (new URL(link.href, window.location.href).searchParams.get("kind") || "全部") === kind
      );
    });
  };

  const applyFilters = () => {
    const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
    let visible = 0;

    cards.forEach((card) => {
      const haystack = (card.dataset.search || "").toLowerCase();
      const matchesQuery = terms.every((term) => haystack.includes(term));
      const matchesCategory = category === "全部" || card.dataset.category === category;
      const matchesKind = kind === "全部" || card.dataset.kind === kind;
      const show = matchesQuery && matchesCategory && matchesKind;

      card.hidden = !show;
      if (show) {
        visible += 1;
      }
    });

    if (countPill) {
      countPill.textContent = String(visible);
    }
    if (sortNote) {
      sortNote.textContent = terms.length ? `共 ${visible} 条匹配` : `共 ${visible} 条`;
    }
    if (resultTitle) {
      resultTitle.textContent = query
        ? `“${query}” 的结果`
        : category !== "全部"
          ? category
          : "全部速查";
    }
    if (emptyState) {
      emptyState.hidden = visible !== 0;
    }
    if (browseNote) {
      browseNote.hidden = visible === 0;
    }
    if (clearLink) {
      clearLink.hidden = !(query || category !== "全部" || kind !== "全部");
    }
  };

  searchInput.addEventListener("input", () => {
    query = searchInput.value.trim();
    applyFilters();
  });

  searchInput.closest("form")?.addEventListener("submit", (event) => {
    event.preventDefault();
    query = searchInput.value.trim();
    applyFilters();
  });

  document.querySelectorAll(".cat-link").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      category = valueFromLink(link);
      updateActive();
      applyFilters();
    });
  });

  document.querySelectorAll(".kind-chip").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      kind = valueFromLink(link);
      updateActive();
      applyFilters();
    });
  });

  clearLink?.addEventListener("click", (event) => {
    event.preventDefault();
    query = "";
    category = "全部";
    kind = "全部";
    searchInput.value = "";
    updateActive();
    applyFilters();
    searchInput.focus();
  });

  updateActive();
  applyFilters();
})();
