let userInput;
let score = 0;
let attempts = 0;

while(score < 10){
    const randomNumber1 = Math.floor(Math.random() * 20);
    const randomNumber2 = Math.floor(Math.random() * 20);
    const correctAnswer = randomNumber1 + randomNumber2;
    userInput = Number(prompt(`${randomNumber1} + ${randomNumber2} = ?`));

    if(userInput === correctAnswer){
        score++;
        attempts++;
    }else{
        alert(`Your answer is wrong, correct answer: ${correctAnswer}`);
    }
};

alert(`good job! score: ${score}, attempts: ${attempts}`);