"use strict";

for (const placeholder of document.querySelectorAll("[data-affiliate]")) {
  const configuredUrl = window.ELEVA_AFFILIATE_LINKS?.[placeholder.dataset.affiliate];
  let destination;
  try {
    destination = new URL(configuredUrl);
  } catch {
    continue;
  }
  if (destination.protocol !== "https:" || destination.username || destination.password) continue;

  const link = document.createElement("a");
  link.className = "button";
  link.href = destination.href;
  link.rel = "sponsored";
  link.textContent = "Shop Now";
  placeholder.replaceWith(link);

  const availability = document.getElementById(placeholder.getAttribute("aria-describedby"));
  if (availability) availability.hidden = true;
}
