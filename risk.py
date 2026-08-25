def r(a, b, c, d, w1, w2, w3, w4):
    x = a*w1+b*w2+c*w3+d*w4
    s = w1+w2+w3+w4
    x = x/s
    if x > 7:
        return "High"
    elif x > 4:
        if x > 5.5:
            return "Medium"
        else:
            return "Medium"
    else:
        return "Low"
