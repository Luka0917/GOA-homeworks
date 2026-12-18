// https://www.codewars.com/kata/590e03aef55cab099a0002e8/train/javascript

function incrementer(nums){
  result = [];
  for(let i = 0; i < nums.length; i++){
    result.push((nums[i] + i+1) % 10);
  }
  return result;
}

// https://www.codewars.com/kata/57eba158e8ca2c8aba0002a0/train/javascript

function last(x) {
    let words = x.split(" ");
    words.sort((a, b) => {
        let lastA = a[a.length - 1];
        let lastB = b[b.length - 1];
        return lastA.localeCompare(lastB);
    });
    return words;
}