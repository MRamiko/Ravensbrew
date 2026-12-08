(() => {
  const buttons = [...document.querySelectorAll("[data-filter]")];
  const products = [...document.querySelectorAll("[data-roast]")];
  const status = document.querySelector("#filter-status");

  function applyFilter(filter) {
    let visible = 0;
    for (const product of products) {
      const show = filter === "all" || product.dataset.roast === filter;
      product.hidden = !show;
      product.classList.toggle("d-none", !show);
      if (show) visible++;
    }
    for (const button of buttons) {
      const selected = button.dataset.filter === filter;
      button.classList.toggle("active", selected);
      button.setAttribute("aria-pressed", String(selected));
    }
    if (status) status.textContent = visible + " products shown";
  }

  for (const button of buttons) {
    button.addEventListener("click", () => applyFilter(button.dataset.filter));
  }
  applyFilter("all");
})();
