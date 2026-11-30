// Loaded in <head> so a saved theme applies before the page is drawn.
(() => {
  const root = document.documentElement;
  const KEY = "theme";
  const systemDark = window.matchMedia("(prefers-color-scheme: dark)");

  // Storage can be unavailable, for example when the browser blocks it.
  const read = () => {
    try { return localStorage.getItem(KEY); } catch { return null; }
  };
  const save = (value) => {
    try { localStorage.setItem(KEY, value); } catch { /* keep for this page only */ }
  };

  const saved = read();
  if (saved === "light" || saved === "dark") root.dataset.theme = saved;

  const isDark = () =>
    root.dataset.theme ? root.dataset.theme === "dark" : systemDark.matches;

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector(".theme-toggle");
    if (!button) return;

    const render = () => {
      button.textContent = isDark() ? "Light mode" : "Dark mode";
    };

    button.addEventListener("click", () => {
      const next = isDark() ? "light" : "dark";
      root.dataset.theme = next;
      save(next);
      render();
    });

    systemDark.addEventListener("change", render);
    render();
    button.hidden = false;
  });
})();
