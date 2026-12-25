from math import sqrt

def volatility(corr, weight=.6, a=.18, b=.07):
    if not -1 <= corr <= 1 or not 0 <= weight <= 1 or min(a,b)<0:
        raise ValueError("Invalid inputs")
    w=weight
    return sqrt(max(0,w*w*a*a+(1-w)**2*b*b+2*w*(1-w)*corr*a*b))

def scenarios():
    return [100*volatility(c) for c in [-.8,-.4,0,.4,.8]]

def contributions(corr, weight=.6, a=.18, b=.07):
    v=volatility(corr,weight,a,b)
    cov=corr*a*b
    w=weight
    if v == 0: return (0,0)
    return (w*(w*a*a+(1-w)*cov)/v,(1-w)*((1-w)*b*b+w*cov)/v)

if __name__ == "__main__":
    print(scenarios())
