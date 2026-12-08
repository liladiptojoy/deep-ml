import numpy as np
def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    c=np.array(a)
    d=np.array(b)
    if len(c)==len(d):
        output = c+d 
        return output.tolist()
    else:
        return -1
        


    pass