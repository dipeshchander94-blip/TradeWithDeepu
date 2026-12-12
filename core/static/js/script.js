
// MOBILE NAVBAR MENU

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", function () {
        navLinks.classList.toggle("active");
    });

    navLinks.querySelectorAll("a").forEach(function (link) {
        link.addEventListener("click", function () {
            navLinks.classList.remove("active");
        });
    });
}


// TRADING RISK CALCULATOR

const calculateButton = document.getElementById("calculate-risk");

if (calculateButton) {

    calculateButton.addEventListener("click", function () {

        const balance = parseFloat(
            document.getElementById("account-balance").value
        );

        const riskPercentage = parseFloat(
            document.getElementById("risk-percentage").value
        );

        const stopLoss = parseFloat(
            document.getElementById("stop-loss").value
        );

        const result = document.getElementById("risk-result");

        // VALIDATION

        if (
            !Number.isFinite(balance) ||
            !Number.isFinite(riskPercentage) ||
            !Number.isFinite(stopLoss) ||
            balance <= 0 ||
            riskPercentage <= 0 ||
            riskPercentage > 100 ||
            stopLoss <= 0
        ) {
            result.innerHTML = `
                <p style="color:#ff7777;">
                    Please enter valid values in all fields.
                    Risk percentage must be between 0 and 100.
                </p>
            `;
            return;
        }

        // CALCULATION

        const riskAmount = (balance * riskPercentage) / 100;
        const riskPerPip = riskAmount / stopLoss;

        // DISPLAY RESULT

        result.innerHTML = `
            <h3>YOUR RISK CALCULATION</h3>

            <p>Account Balance:
                <strong>$${balance.toFixed(2)}</strong>
            </p>

            <p>Risk Percentage:
                <strong>${riskPercentage}%</strong>
            </p>

            <p>Stop Loss:
                <strong>${stopLoss} Pips</strong>
            </p>

            <p>Risk Amount:
                <strong>$${riskAmount.toFixed(2)}</strong>
            </p>

            <p>Risk Per Pip:
                <strong>$${riskPerPip.toFixed(2)}</strong>
            </p>
        `;
    });
}
