# preceptron implelemtation for logic gates - Case 1. NOT Gate.

# INPUT A       OUTPUT 
#   0             1
#   1             0

# What are we doing here? -> We are implementing the NOT gate with perceptron.

# What do we need? We need an input layer and a neuron -> consists of an adder and a step function(or other activation functions)

# This is the main loop that runs and trains the model.
def main_loop_to_train ():

    weights = [0.4]
    bias = 0.2

    inputs = [[0], [1]]
    outputs = [1, 0]

    epoches = 6

    u = 0.3

    i = 0

    activ_out = 0

    turn = 0

    while epoches > 0:

        if i > 1:
            i = 0
            epoches -= 1

        print("epoch going on : ", epoches)
        print("turn going on : " , turn)

        print("value of i : ", i)

        sum_output = weights[0]*inputs[i][0] + bias
        print("value of sum_output : ", sum_output)

        if sum_output > 0:
            activ_out = 1
        elif sum_output <= 0:
            activ_out = 0

        print("value of activ_out : ", activ_out)

        difference_output = outputs[i] - activ_out
        print("value of difference_output: ", difference_output)

        weights[0] += u*difference_output*inputs[i][0]
        print("updated weights : ", weights)

        bias += u*difference_output
        print("updated bias : ", bias)

        print("*" * 20)

        i += 1

        turn += 1

    return [bias, weights]

def perceptron_NOT():

    result = main_loop_to_train()
    print(result)