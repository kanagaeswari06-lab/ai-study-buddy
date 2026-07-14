const btn = document.getElementById("themeBtn");

btn.onclick = function(){

    document.body.classList.toggle("dark");

    if(document.body.classList.contains("dark")){
        btn.innerHTML="☀️ Light Mode";
    }
    else{
        btn.innerHTML="🌙 Dark Mode";
    }

}
const form = document.querySelector("form");
const typing = document.getElementById("typing");

form.addEventListener("submit", function(){
    typing.style.display = "block";
});
const micBtn = document.getElementById("micBtn");
const question = document.getElementById("question");

const SpeechRecognition =
    window.SpeechRecognition || window.webkitSpeechRecognition;

const recognition = new SpeechRecognition();

recognition.lang = "en-US";
recognition.interimResults = false;
recognition.maxAlternatives = 1;

micBtn.addEventListener("click", function () {
    recognition.start();
});

recognition.onresult = function (event) {
    const text = event.results[0][0].transcript;
    question.value = text;
};

recognition.onerror = function (event) {
    alert("Speech Error: " + event.error);
    console.log(event.error);
};
const speakButtons = document.querySelectorAll(".speakBtn");

speakButtons.forEach(function(button){

    button.addEventListener("click", function(){

        const text = this.parentElement.querySelector(".answer-text").innerText;

        const speech = new SpeechSynthesisUtterance(text);

        speech.lang = "en-US";

        speech.rate = 1;

        window.speechSynthesis.speak(speech);

    });

});