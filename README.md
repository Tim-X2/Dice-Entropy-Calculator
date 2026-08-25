# Dice-Entropy-Calculator
Calculates entropy of dice (in bits) based on recorded throws across various, user-specified conditions. Type of dice and throws per condition are configurable. Displays mean average, mode, median, and range. Compares optimum entropy of given die to calculated entropy based on input, along with percentage randomness.

Check the fairness of your dice or RNG! Ensure your cold wallet seeds are secure and truly random! Compare the randomness of dice on different surfaces!

Handles invalid input (invalid characters, numbers out of range, empty input) without crashing.

## Example Ouput
```
- - - - - DICE ANALYST - - - - -

What size of die are you using?
 > D6
How many throws per condition will you perform?
 > 6

- - Create condition names - -
Enter 'exit' to stop

Enter condition > test  
Enter condition > exit
Exiting...

- - - - - PREPARE CONDITION <TEST> - - - - -
[enter] to proceed > 
Enter throw 1 > 3
Enter throw 2 > 4
Enter throw 3 > 1
Enter throw 4 > 5
Enter throw 5 > 2
Enter throw 6 > 1



Throws logged!

- - CONDITION <TEST> ANALYSIS - -
 [enter] to proceed with analysis >  
- - - - - CONDITION <TEST> STATS - - - - -

Maximum entropy (bits) for D6: 2.58496
Calculated entropy (bits): 2.25163 (87.10% of maximum)

Mean: 2.67
Median: 2
Mode: 1
Range: 4

Number counts and probabilities:
1 : 2 times : 0.333 chance
2 : 1 times : 0.167 chance
3 : 1 times : 0.167 chance
4 : 1 times : 0.167 chance
5 : 1 times : 0.167 chance
6 : 0 times : 0.000 chance
```
