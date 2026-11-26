// ---- Modal helpers ----
function openModal(id) { document.getElementById(id).classList.add("open"); }
function closeModal(id) { document.getElementById(id).classList.remove("open"); }

document.querySelectorAll("[data-open]").forEach(function (el) {
  el.addEventListener("click", function () { openModal(el.dataset.open); });
});
document.querySelectorAll("[data-close]").forEach(function (el) {
  el.addEventListener("click", function () { closeModal(el.dataset.close); });
});
document.querySelectorAll(".modal-backdrop").forEach(function (bg) {
  bg.addEventListener("click", function (e) { if (e.target === bg) bg.classList.remove("open"); });
});
document.addEventListener("keydown", function (e) {
  if (e.key === "Escape") document.querySelectorAll(".modal-backdrop.open").forEach(function (m) { m.classList.remove("open"); });
});

// ---- Live image preview before upload ----
document.querySelectorAll("input[data-preview]").forEach(function (input) {
  input.addEventListener("change", function () {
    var file = input.files[0];
    var target = document.getElementById(input.dataset.preview);
    var submit = document.getElementById(input.dataset.submit);
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function (e) { target.src = e.target.result; };
    reader.readAsDataURL(file);
    if (submit) submit.disabled = false;
  });
});

// ---- Post composer filename label ----
var postImg = document.getElementById("post-image-input");
if (postImg) {
  postImg.addEventListener("change", function () {
    document.getElementById("post-image-name").textContent = postImg.files[0] ? postImg.files[0].name : "Photo";
  });
}

// ---- Like toggle (front-end only) ----
document.querySelectorAll(".like-btn").forEach(function (btn) {
  btn.addEventListener("click", function () { btn.classList.toggle("liked"); });
});

// ---- Auto-hide toasts ----
setTimeout(function () {
  document.querySelectorAll(".toast").forEach(function (t) { t.style.display = "none"; });
}, 4000);
