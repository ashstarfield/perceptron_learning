# This is the main class from where the user selects the input- which perceptron they want to run and then proceeds to proviode
# the user input


# What is the perceptron and how does it look like
# Input Layer - Consists of Inputs (ofcourse) and a Bias - same for all the operations. What changes? we change the weights and bias
# with the progerssive learning - what happens to the inputs? it remains same for a single layered perceptron
# we just add a loop that create a domain of learning/ a repeated space for the perceptron to learn progressively.


# Import all the perceptrons
import AND.perceptron_AND_gate
import OR.perceptron_OR_gate
import NOT.perceptron_NOT_gate

def select_the_perceptron():
    while True:    
        print(f"Hi, welcome to the perceptron learner, please select a perceptron form the list below :")
        print(f"1. AND Gate Perceptron")
        print(f"2. OR Gate Perceptron")
        print(f"3. NOT Gate Perceptron")
        print(f"4. Exit")
        selection = int(input("Please select one one of the number corrosponding to the gate name (1 or 2 or 3 or 4) : "))
        if selection not in [1, 2, 3, 4]:
            print("!! Incorrect number, take the input once again !!")
        elif selection == 4 :
            break

        return selection


def main():
    val = select_the_perceptron()

    if val == 1:
        AND.perceptron_AND_gate.perceptron_AND()
    elif val == 2:
        OR.perceptron_OR_gate.perceptron_OR()
    elif val == 3:
        NOT.perceptron_NOT_gate.perceptron_NOT()
    
    

if __name__ == "__main__":
    main()


    