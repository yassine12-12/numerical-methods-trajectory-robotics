import numpy as np

def calcBezierCurve(P0, P1, P2, P3, u):
 
    #𝑢 ∈ [0,1] based on lecture 5 page 54
    if not (0 <= u <= 1):
        raise ValueError(f"𝑢 ∈ [0,1")
    
    # Convert control points to NumPy arrays
    P0, P1, P2, P3 = map(np.array, (P0, P1, P2, P3))
    
    # Compute Bernstein polynomials based on Lecture 5 page 59
    B0 = (1 - u) ** 3
    B1 = 3 * (1 - u) ** 2 * u
    B2 = 3 * (1 - u) * u ** 2
    B3 = u ** 3

    #𝑸 a vector containing the value of the Cubic Bѐzier Curve at the given interpolation point 𝒖.
    Q = B0 * P0 + B1 * P1 + B2 * P2 + B3 * P3

    return Q



# Testing 
try:
    #example in alaecture 5 page 57 in R2 u=0.5
    P0 = [0, 0]
    P1 = [3, 2]
    P2 = [7, 2]
    P3 = [10, 0]
    u = 0.5 
    Q = calcBezierCurve(P0, P1, P2, P3, u)
    print("Q:", Q)
except ValueError as e:
    print("Error:", e)



