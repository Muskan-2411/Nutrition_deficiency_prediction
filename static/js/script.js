// ===============================
// Smooth Scroll
// ===============================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener('click', function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute('href')).scrollIntoView({

            behavior: 'smooth'

        });

    });

});


// ===============================
// Prediction Button Loading Effect
// ===============================

const form = document.querySelector("form");

if(form){

    form.addEventListener("submit", function(){

        const btn = document.querySelector("button[type='submit']");

        btn.innerHTML =
        '<span class="spinner-border spinner-border-sm"></span> Predicting...';

        btn.disabled = true;

    });

}


// ===============================
// Navbar Active Link
// ===============================

const currentPage = window.location.pathname;

document.querySelectorAll(".nav-link").forEach(link=>{

    if(link.getAttribute("href")==currentPage){

        link.classList.add("active");

    }

});


// ===============================
// Card Hover Animation
// ===============================

const cards = document.querySelectorAll(".card");

cards.forEach(card=>{

    card.addEventListener("mouseenter",()=>{

        card.style.transform="translateY(-8px)";

    });

    card.addEventListener("mouseleave",()=>{

        card.style.transform="translateY(0px)";

    });

});


// ===============================
// Page Fade In
// ===============================

window.onload = function(){

    document.body.style.opacity="0";

    setTimeout(function(){

        document.body.style.transition="opacity 0.7s";

        document.body.style.opacity="1";

    },100);

};


// ===============================
// Console Message
// ===============================

console.log("Nutrition Deficiency Prediction Project Loaded Successfully");