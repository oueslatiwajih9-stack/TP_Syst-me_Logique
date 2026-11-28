for a in [0,1]:
    for b in [0,1]:
        f= (a and b) or (a and (not b))
        g= a and (a or b)
        h= a or (a and b)
        print(a, b, int(bool(f)), int(bool(g)), int(bool(h)))