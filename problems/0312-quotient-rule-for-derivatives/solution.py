import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    a=np.array(g_coeffs)
    b=np.array(h_coeffs)
    a1=np.polyder(a,m=1)
    b1=np.polyder(b,m=1)
    av=np.polyval(a,x)
    bv=np.polyval(b,x)
    a1v = np.polyval(a1, x)
    b1v = np.polyval(b1, x)
    c=(bv*a1v-av*b1v)/bv**2
    return c.tolist()


    pass