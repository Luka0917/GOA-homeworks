// 1) შექმენით html და js ფაილები html ში უბრალოდ დააკავშირდეთ თქვენი ჯავასკრიპტის ფაილი, 
// შემდეგ ჯავასკრიპტის ფაილში შექმენით კონსტანტა სადაც შეინახავთ შემთხვევით რიცხვს Math.floor(Math.random() * 50), 
// შემდეგ შექმენით ორი ცვლადი userINput და score, თქვენი დავალებაა მომხმარებელს იქამდე შემოატანინოთ რიცხვი სანამ შემთხვევით რიცხვს არ გაარტყამს 
// თან უნდა დაითვალოთ მცდელობების რაოდენობა აგრეთვე მომხმარებელი უნდა მიანიშნოთ უფრო დიდი რიცხვი შეიტანოს თუ უფრო პატარა, 
// როდესაც სწორად შემოიტანს რიცხვს მიულოცეთ და აგრეთვე გამოუტანეთ მცდელკობების რაოდენობა alert ფუნქციის გამოყენებით

const randomNumber = Math.floor(Math.random() * 50);

let userInput;
let score = 0;

while(userInput !== randomNumber){
    userInput = Number(prompt("Enter number:"));
    score++;

    if(userInput > randomNumber){
        alert("Try lower number");
    }else if(userInput < randomNumber){
        alert("Try higher number");
    }
}

alert(`you guessed the number! your score: ${score}`);