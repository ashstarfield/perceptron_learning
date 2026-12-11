# preceptron implelemtation for logic gates - Case 1. AND Gate.

# Input A       Input B     Output
#   0             0           0
#   0             1           0
#   1             0           0
#   1             1           1


# What do we do here? -> Create a perceptron that learns to give output for a AND gate.

# What do we need? We need an input layer and a neuron -> consists of an adder and a step function(or other activation functions)

# This is the main loop that runs the entire learning sequence.
def main_loop_to_train():

    # So Lets Define our weights and bias
    weights = [0, 0.2]
    bias = 0.5

    # Lets also define our inputs, standard inputs that loops through till the learning is going on
    inputs = [[0,0],[0,1],[1,0],[1,1]]
    outputs = [0,0,0,1]

    # learning rate
    u = 0.8

    # 20 epoches are fine here, the model converges after 16 steps only
    epoches = 5

    activ_out = 0

    i = 0 # counter to parse the input n loop
    turn = 0 # which turn is going on -> turn = total number of times the training is being performed

    while epoches > 0:
        # this is to iterate the input loop, if the counter goes over 4 return to 0, this goes up till the learning is going on
        
        if i > 3:
            i = 0
            epoches -= 1

        print("epoch going on : ", epoches)
        print("turn going on : " , turn)

        print("value of i : ", i)

        sum_output = inputs[i][0]*weights[0] + inputs[i][1]*weights[1] + bias

        print("value of sum_output : ", sum_output)

        # Apply activation function
        if sum_output > 0 :
            activ_out = 1
        elif sum_output <= 0:
            activ_out = 0

        print("value of activ_out : ", activ_out)

        difference_output = outputs[i] - activ_out
        print("value of difference_output: ", difference_output)
        
        # update weights
        weights[0] = weights[0] + u*difference_output*inputs[i][0]
        weights[1] = weights[1] + u*difference_output*inputs[i][1]

        print("updated weights : ", weights)

        # update bias
        bias = bias + u*difference_output

        print("updated bias : ", bias)

        print("*" * 20)

        i+=1
        turn += 1

    return [bias, weights]
        

def perceptron_AND():
    result = main_loop_to_train()
    print(result)