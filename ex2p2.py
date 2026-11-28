for A in [0,1]:
    for B in [0,1]:
        nand = not (bool(A) and bool(B))
        nor = not (bool(A) and bool(B))
        xor = (bool(A) and not bool(B)) or (not bool(A) and bool(B))
        xnor = not xor
        print(A, B, int(nand), int(nor), int(xor), int(xnor))