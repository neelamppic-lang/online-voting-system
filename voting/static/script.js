// =============== 🌟 CONFETTI EFFECT ON SUCCESS PAGE =================
function launchConfetti() {
    if (typeof confetti !== "undefined") {
        confetti({
            particleCount: 200,
            spread: 70,
            origin: { y: 0.6 },
            colors: ['#00c9a7', '#1a73e8', '#ffb300', '#ff4081']
        });
    }
}

// Trigger confetti automatically if an element with id="success-box" exists
window.addEventListener('DOMContentLoaded', () => {
    const successBox = document.querySelector('.success-box');
    if (successBox) {
        launchConfetti();
        setTimeout(() => {
            window.location.href = "/elections/"; // Auto redirect
        }, 5000);
    }
});

// =============== 🎨 SMOOTH PAGE TRANSITION =================
document.addEventListener("DOMContentLoaded", () => {
    document.body.style.opacity = 0;
    document.body.style.transition = "opacity 0.8s ease-in-out";
    setTimeout(() => (document.body.style.opacity = 1), 50);
});

// =============== 🖱️ BUTTON HOVER EFFECT =================
const buttons = document.querySelectorAll(".btn");
buttons.forEach(btn => {
    btn.addEventListener("mouseenter", () => {
        btn.style.transform = "scale(1.05)";
        btn.style.transition = "transform 0.2s ease";
        btn.style.boxShadow = "0 4px 12px rgba(0, 0, 0, 0.2)";
    });
    btn.addEventListener("mouseleave", () => {
        btn.style.transform = "scale(1)";
        btn.style.boxShadow = "none";
    });
});

// =============== 🧠 SUCCESS TEXT TYPING ANIMATION =================
function typeText(element, text, speed = 50) {
    let i = 0;
    const interval = setInterval(() => {
        element.innerHTML += text.charAt(i);
        i++;
        if (i >= text.length) clearInterval(interval);
    }, speed);
}

const successHeading = document.querySelector(".success-heading");
if (successHeading) {
    const text = successHeading.dataset.text || successHeading.innerText;
    successHeading.innerHTML = "";
    typeText(successHeading, text, 40);
}

// =============== 🌙 LIGHT/DARK MODE TOGGLE (optional) =================
const toggle = document.querySelector("#theme-toggle");
if (toggle) {
    toggle.addEventListener("click", () => {
        document.body.classList.toggle("dark-mode");
        if (document.body.classList.contains("dark-mode")) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
    });
}

// Apply saved theme
window.addEventListener("load", () => {
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark-mode");
    }
});
