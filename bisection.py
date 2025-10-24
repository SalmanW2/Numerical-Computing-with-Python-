import math as mh

X0 = float(input("Enter 1st intervsl: "))
X1 = float(input("Enter 2nd intervsl: "))

iteration = 0
while(1):
    
    if iteration > 100:
        print(f"Increase the iteration more then {iteration}")
        break

    f0 = 3*X0 + mh.sin(X0) - mh.exp(X0)
    f1 = 3*X1 + mh.sin(X1) - mh.exp(X1)

    if f0 == 0 or abs(f0) < 0.01 :
        print(f"Root lie at {X0} on iteration {iteration} where f0 is {f0}")
        break
    elif f1 == 0 or abs(f1) < 0.01:
        print(f"Root lie at {X1} on itertation {iteration} where f0 is {f0}")
        break
    else:
        iteration = iteration + 1
        if f0*f1 > 0:
            print("Root doesn't lie between given Intervals. ")
        else:
            Xp = (X0 + X1)/2
            fp = 3*Xp + mh.sin(Xp) - mh.exp(Xp)
            
            if fp*f1 > 0:
                 X1 = Xp
            else:
                X0 = Xp
                