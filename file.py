for A in [0,1]:
    for B in [0,1]:
        S_and=bool(A) and bool(B)
        S_or=bool(A) or bool(B)
        print (A, B, int(S_and), int(S_or))