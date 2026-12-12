
// OFFLINE NUMBER GUESSING GAME

const difficulty = document.getElementById("difficulty");
const guessInput = document.getElementById("guessInput");
const guessButton = document.getElementById("guessButton");
const restartButton = document.getElementById("restartButton");

const message = document.getElementById("message");
const attemptsDisplay = document.getElementById("attempts");
const scoreDisplay = document.getElementById("score");

// Difficulty settings
const levels = {
    easy: { max: 10, attempts: 5, points: 10 },
    medium: { max: 50, attempts: 7, points: 20 },
    hard: { max: 100, attempts: 10, points: 30 }
};

// Game variables
let secretNumber;
let remainingAttempts;
let gameOver = false;
let totalScore = Number(localStorage.getItem("totalScore")) || 0;

// Start game
function startGame() {
    const level = levels[difficulty.value];

    secretNumber = Math.floor(Math.random() * level.max) + 1;
    remainingAttempts = level.attempts;
    gameOver = false;

    message.textContent =
        `Guess a number between 1 and ${level.max}!`;

    attemptsDisplay.textContent = remainingAttempts;
    scoreDisplay.textContent = totalScore;

    guessInput.value = "";
    guessInput.min = 1;
    guessInput.max = level.max;
    guessInput.disabled = false;

    guessButton.disabled = false;
    restartButton.hidden = true;
}

// Check guess
function checkGuess() {
    if (gameOver) return;

    const value = guessInput.value.trim();

    if (value === "") {
        message.textContent = "Please enter a number!";
        return;
    }

    const guess = Number(value);
    const level = levels[difficulty.value];

    if (!Number.isInteger(guess) || guess < 1 || guess > level.max) {
        message.textContent =
            `Enter a whole number between 1 and ${level.max}!`;
        return;
    }

    remainingAttempts--;

    attemptsDisplay.textContent = remainingAttempts;

    if (guess === secretNumber) {
        const earnedPoints =
            level.points + (remainingAttempts * 2);

        totalScore += earnedPoints;

        localStorage.setItem("totalScore", totalScore);

        scoreDisplay.textContent = totalScore;

        message.textContent =
            `🎉 Correct! You earned ${earnedPoints} points!`;

        endGame();

    } else if (remainingAttempts === 0) {
        message.textContent =
            `😢 Game over! The number was ${secretNumber}.`;

        endGame();

    } else if (guess < secretNumber) {
        message.textContent = "Too low! Try a higher number.";
    } else {
        message.textContent = "Too high! Try a lower number.";
    }

    guessInput.value = "";

    if (!gameOver) {
        guessInput.focus();
    }
}

// End game
function endGame() {
    gameOver = true;
    guessInput.disabled = true;
    guessButton.disabled = true;
    restartButton.hidden = false;
}

// Button events
guessButton.addEventListener("click", checkGuess);

restartButton.addEventListener("click", startGame);

difficulty.addEventListener("change", startGame);

// Press Enter to guess
guessInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        checkGuess();
    }
});

// Display saved score and start
scoreDisplay.textContent = totalScore;
startGame();
