const questionInput = document.querySelector("#question");
const form = document.querySelector("#question-form");
const submitButton = document.querySelector("#submit-button");
const sampleButtons = document.querySelectorAll(".sample-button");

sampleButtons.forEach((button) => {
  button.addEventListener("click", () => {
    questionInput.value = button.dataset.question;
    questionInput.focus();
  });
});

if (form && submitButton) {
  form.addEventListener("submit", () => {
    submitButton.disabled = true;
    submitButton.textContent = "Generating...";
  });
}
