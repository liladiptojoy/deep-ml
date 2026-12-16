import numpy as np
def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    value,coutns=np.unique(samples,return_counts=True)
    out=[]
    N=np.size(samples)
    for i in range(np.size(value)):
        
        ex_v=coutns[i]/N
        out.append((int(value[i]),float(ex_v)))
    return out

    pass