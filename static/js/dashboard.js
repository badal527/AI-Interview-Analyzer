const form = document.querySelector("form");
const btn = document.getElementById("analyzeBtn");

form.addEventListener("submit", function () {

    btn.disabled = true;

    btn.innerHTML = `
        <i class="fa-solid fa-spinner fa-spin"></i>
        Processing...
    `;

});