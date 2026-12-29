function printNumbers(numbers) {
    console.log("Printing all numbers:");

    for (let i = 0; i < numbers.length - 1; i++) {
        console.log(numbers[i]);
    }

    console.log("Finished printing.");
}

const numbers = [10, 20, 30, 40, 50];

printNumbers(numbers);
