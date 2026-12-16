import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    if isinstance(data,(list,np.ndarray)):
        c=np.array(data)
    mean=np.mean(c)
    median=np.median(c)
    v,cc=np.unique(data,return_counts=True)
    mode=v[np.argmax(cc)]
    variance=np.var(c)
    std=np.std(c)
    t25t=np.percentile(c,25)
    t50t=np.percentile(c,50)
    t75t=np.percentile(c,75)
    inte_range=t75t-t25t
    di={
        "mean":float(mean),
        "median":float(median),
        "mode":float(mode),
        "variance":float(variance),
        "standard_deviation":float(std),
        "25th_percentile":float(t25t),
        "50th_percentile":float(t50t),
        "75th_percentile":float(t75t),
        "interquartile_range":float(inte_range)
    }
    

    return di
    pass