import math


class Condition:
    def __init__(self, name):
        self.name = name
        self.values = []

        self.counts = {}
        self.probabilities = {}

        self.mean = float()
        self.median = int()
        self.mode = int()
        self.range = int()
        self.entropy = float()
    

    def getStatistics(self):
        #print(self.values, self.counts, self.probabilities)

        self.values = sorted(self.values)

        for v in self.values: # count values
            self.counts[v] += 1
            self.probabilities[v] = (self.counts[v] / len(self.values)) # probability = count / total throws
                
        # find mean
        for v in self.values:
            self.mean += v
        self.mean = self.mean/len(self.values)
        
        # find median
        self.median = self.values[int( (len(self.values)-1) /2 )]

        # find mode by sorting in order of dict values (counts)
        frequencyOrdered = sorted(self.counts, key=lambda x:self.counts[x], reverse=True)
        self.mode = frequencyOrdered[0]

        # find range
        maximum = self.values[len(self.values)-1]
        minimum = self.values[0]
        self.range = maximum - minimum

        # find entropy
        self.entropy = calculateEntropy(list(self.probabilities.values()))
    

    def displayStatistics(self):
        print(f"- - - - - CONDITION <{self.name}> STATS - - - - -\n")

        print(f"Maximum entropy (bits) for D{Heap.diceMax}: {Heap.perfectEntropy:.5f}")
        print(f"Calculated entropy (bits): {self.entropy:.5f} ({self.entropy/Heap.perfectEntropy*100:.2f}% of maximum)\n")


        print(f"Mean: {self.mean:.2f}")
        print(f"Median: {self.median}")
        print(f"Mode: {self.mode}")
        print(f"Range: {self.range}")
        print("\nNumber counts and probabilities:")

        for i in self.counts:
            print(f"{i} : {self.counts[i]} times : {self.probabilities[i]:.3f} chance")



class DataHeap: # easy global variables
    def __init__(self):
        self.conditions = []

        self.diceMax = int()
        self.diceMin = 1
        self.throwsPerTest = int()
        self.perfectEntropy = float()

Heap = DataHeap()



def robustInput(prompt, type=str, minimum=None, maximum=None):
    loop = True

    while loop:
        inp = input(prompt).strip()

        if inp == '': # reject void
            print("\nInput must not be empty.")
            continue

        try: # type
            inp = type(inp)

            if minimum != None:
                if inp < minimum:
                    print(f"\nInput must be >= {minimum}.")
                    continue

            if maximum != None:
                if inp > maximum:
                    print(f"\nInput must be <= {maximum}.")
                    continue

        except:
            print("\nInvalid input type.")
            continue

        loop = False # assuming block has not been skipped by continue, and inp is valid.

    return inp



def calculateEntropy(data):
    total = float()

    for i in range(len(data)):
        if data[i] > 0:
            individual = math.log2(abs(data[i])) * (data[i]) * -1
            total += individual
    
    return total



def initialise():
    print("- - - - - DICE ANALYST - - - - -\n")
    Heap.diceMax = int(robustInput("What size of die are you using?\n > D", type=int, minimum=2))
    Heap.throwsPerTest = int(robustInput("How many throws per condition will you perform?\n > ", type=int, minimum=2))

    Heap.perfectEntropy = math.log2(abs(1/Heap.diceMax)) * -1

    print("\n- - Create condition names - -\nEnter 'exit' to stop\n")
    loop = True

    while (loop):

        inp = robustInput("Enter condition > ").upper()
        if (inp != "EXIT"):
            Heap.conditions.append(Condition(name=inp))
        else:
            print("Exiting...\n")
            loop = False
    
    for condition in Heap.conditions:
        for i in range(1, Heap.diceMax+1):
            condition.counts.update({i:0})
            condition.probabilities.update({i:0})



def getThrows(condition):
    for i in range(Heap.throwsPerTest):
        condition.values.append(int(robustInput(f"Enter throw {i+1} > ", type=int, minimum=1, maximum=Heap.diceMax)))



def main():
    # PERFECT VALUE: ~2.585 bits
    #print(  math.log2((1/6)) * (-1)  )
    #print(calculateEntropy([(1/6), (1/6), (1/6), (1/6), (1/6), (1/6)]))

    initialise() # get initial variables, store in Heap

    for condition in Heap.conditions: # get data
        input(f"- - - - - PREPARE CONDITION <{condition.name}> - - - - -\n[enter] to proceed > ")
        getThrows(condition)
        print('\n')
    
    print("\nThrows logged!\n")

    for condition in Heap.conditions:
        input(f"- - CONDITION <{condition.name}> ANALYSIS - -\n [enter] to proceed with analysis > ")
        condition.getStatistics()
        condition.displayStatistics()



if __name__ == "__main__":
    main()

