document.addEventListener("DOMContentLoaded", function () {
    const resultBox = document.getElementById("resultBox");
    const copyResultBtn = document.getElementById("copyResultBtn");
    const finalAnswer = document.getElementById("finalAnswer");
    const resetBtn = document.getElementById("resetBtn");
    const calculatorForm = document.getElementById("calculatorForm");
    const expressionInput = document.getElementById("expression");
    const screenExpression = document.getElementById("screenExpression");
    const clearExpressionBtn = document.getElementById("clearExpressionBtn");
    const calcKeys = document.querySelectorAll(".calc-key[data-insert]");

    function updateScreen() {
        if (screenExpression && expressionInput) {
            screenExpression.textContent = expressionInput.value || "f(x) =";
        }
    }

    if (expressionInput) {
        expressionInput.addEventListener("input", updateScreen);
        updateScreen();
    }

    calcKeys.forEach(function (key) {
        key.addEventListener("click", function () {
            if (!expressionInput) return;

            const insertValue = key.getAttribute("data-insert");
            const start = expressionInput.selectionStart;
            const end = expressionInput.selectionEnd;
            const currentValue = expressionInput.value;

            expressionInput.value =
                currentValue.substring(0, start) +
                insertValue +
                currentValue.substring(end);

            expressionInput.focus();
            expressionInput.selectionStart = expressionInput.selectionEnd =
                start + insertValue.length;

            updateScreen();
        });
    });

    if (clearExpressionBtn && expressionInput) {
        clearExpressionBtn.addEventListener("click", function () {
            expressionInput.value = "";
            expressionInput.focus();
            updateScreen();
        });
    }

    if (resultBox && finalAnswer) {
        resultBox.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });
    }

    if (copyResultBtn && finalAnswer) {
        copyResultBtn.addEventListener("click", function () {
            const textToCopy = finalAnswer.innerText.trim();

            navigator.clipboard.writeText(textToCopy)
                .then(() => {
                    copyResultBtn.textContent = "Copied!";
                    setTimeout(() => {
                        copyResultBtn.textContent = "Copy Final Answer";
                    }, 1500);
                })
                .catch(() => {
                    copyResultBtn.textContent = "Copy Failed";
                    setTimeout(() => {
                        copyResultBtn.textContent = "Copy Final Answer";
                    }, 1500);
                });
        });
    }

    if (resetBtn && calculatorForm && expressionInput) {
        resetBtn.addEventListener("click", function () {
            setTimeout(() => {
                calculatorForm.reset();
                expressionInput.value = "";
                updateScreen();
            }, 50);
        });
    }
});