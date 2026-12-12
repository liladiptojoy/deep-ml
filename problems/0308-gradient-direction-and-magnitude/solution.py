import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    arr=np.array(gradient)
    magnitude=np.linalg.norm(arr,ord=2)
    direction=arr/magnitude
    des_dir=-arr/magnitude
    if magnitude == 0:
        d={'magnitude':float(magnitude),
        'direction':np.nan_to_num(direction,nan=0.0).tolist(),'descent_direction':np.nan_to_num(des_dir,nan=0.0).tolist()}
        return d
    else:
 
        c={'magnitude':float(magnitude),
        'direction':direction.tolist(),'descent_direction':des_dir.tolist()
        }
        return c 
    
    pass