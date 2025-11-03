import math as mh

X0 = float(input("Enter Interval: "))
tollerance = float(input("Enter tolerance of desired root at function: "))
iteration = int(input("Enter number of iterations you want: "))

t_iter = iteration 

while (1):

    if iteration < 0:
        print(f"Increase No. of Iteration more then {t_iter}.")
        break

    iteration = iteration -1

    f0 = 3*X0 + mh.sin(X0) - mh.exp(X0)
    Df0 = 3 + mh.cos(X0) - mh.exp(X0)

    Xp = X0 - (f0/Df0)

    fp = 3*Xp + mh.sin(Xp) - mh.exp(Xp)

    if abs(fp) <= tollerance:
        print(f"Desired root is {Xp} at iteration {t_iter - iteration} where function is {fp}.")
        break
    else:
        X0 = Xp


    

