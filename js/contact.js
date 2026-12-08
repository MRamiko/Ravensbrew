(() => {
  const form = document.querySelector("#contact-form");
  const status = document.querySelector("#form-status");
  if (!form || !status) return;

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    status.textContent = "Your message passed validation. This is a demonstration; no information has been sent or stored.";
  });
  form.addEventListener("input", () => {
    status.textContent = "";
  });
})();
