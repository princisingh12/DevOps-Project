// Simple client-side interactivity for ABC Technologies website
document.addEventListener("DOMContentLoaded", function () {
  const year = new Date().getFullYear();
  const yearSpan = document.getElementById("year");
  if (yearSpan) yearSpan.textContent = year;

  const form = document.getElementById("contactForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      document.getElementById("status").textContent =
        "Thank you! Your message has been received.";
      form.reset();
    });
  }
});
