
document.addEventListener("DOMContentLoaded", function () {

    const questionInput = document.getElementById("question");
    const charCount = document.getElementById("charCount");
    const sqlForm = document.getElementById("sqlForm");
    const generateBtn = document.getElementById("generateBtn");
    const copyBtn = document.getElementById("copyBtn");
    const sqlOutput = document.querySelector("#sqlOutput code");

    // Character counter
    function updateCharacterCount() {
        charCount.textContent =
            `${questionInput.value.length} / 1000 characters`;
    }

    questionInput.addEventListener("input", updateCharacterCount);

    // Initialize character count
    updateCharacterCount();


    // Example questions
    const exampleButtons = document.querySelectorAll(".example-btn");

    exampleButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            questionInput.value = this.dataset.question;

            updateCharacterCount();

            questionInput.focus();

        });

    });


    // Generate SQL form submission
    sqlForm.addEventListener("submit", function (event) {

        if (!questionInput.value.trim()) {

            event.preventDefault();

            alert("Please enter your question.");

            questionInput.focus();

            return;

        }

        generateBtn.disabled = true;
        generateBtn.textContent = "Generating SQL...";

    });


    // Copy generated SQL
    copyBtn.addEventListener("click", async function () {

        const query = sqlOutput.textContent.trim();

        if (!query || query === "Your SQL query will appear here...") {
            return;
        }

        try {

            await navigator.clipboard.writeText(query);

            copyBtn.textContent = "Copied!";

            setTimeout(function () {
                copyBtn.textContent = "Copy SQL";
            }, 2000);

        } catch (error) {

            alert("Unable to copy SQL. Please copy it manually.");

        }

    });

});
