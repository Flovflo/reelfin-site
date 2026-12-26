(() => {
  const button = document.querySelector("[data-copy]");
  const address = document.getElementById("manifest");
  const status = document.querySelector(".manifest [role=status]");
  if (!button || !address || !status) return;
  button.hidden = false;
  button.addEventListener("click", async () => {
    status.textContent = "";
    try {
      await navigator.clipboard.writeText(address.value);
      status.textContent = button.dataset.done;
    } catch {
      address.focus();
      address.select();
      status.textContent = button.dataset.manual;
    }
  });
})();
