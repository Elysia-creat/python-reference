(() => {
  const searchInput = document.querySelector("#search-input");
  const params = new URLSearchParams(window.location.search);

  if (searchInput && params.get("focus") === "1") {
    searchInput.focus();
    params.delete("focus");
    const query = params.toString();
    history.replaceState(
      null,
      "",
      window.location.pathname + (query ? `?${query}` : "") + window.location.hash
    );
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
      window.location.assign("/?focus=1");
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
})();
