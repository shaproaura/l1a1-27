def find_prob(a,b):

    if a==1:
        prob_a = 0.2
        if b==1:
            prob_bga = 0.85
        elif b == 2:
            prob_bga = 0.15
        else:
            print("Invalid choice")
        prob_a_b = prob_a * prob_bga
        print("Probality is given a: ", prob_bga)
        print("Probality of both the events occuring: ", prob_a_b)

    elif a == 2:
        prob_a = 0.8
        if b == 1:
            prob_bga = 0.02
        elif b == 2:
            prob_bga = 0.98
        else:
            print("Invalid choice")
        prob_a_b = prob_a * prob_bga
        print("Probality is given a: ", prob_bga)
        print("Probality of both the events occuring: ", prob_a_b)

    else:
        print("Invalid Choice")

print("Let's calculate the probality, Please enter choices for the events...")

print("Person has step throat ? \n1) Yes \n2) No")
a = int( input("Enter your choice (1/2): "))

print("Person has tested positive ? \n1) Yes \n2) No")
b = int( input("Enter your choice (1/2): "))

print("Probabilition for the event a and b: ")
find_prob(a,b)
