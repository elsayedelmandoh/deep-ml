import numpy as np
exec("def linear_regression_gradient_descent(X,y,alpha,iterations):\n    X=np.asarray(X,dtype=float); y=np.asarray(y,dtype=float).reshape(-1,1); m,n=X.shape; theta=np.zeros((n,1))\n    for _ in range(int(iterations)):\n        theta=theta-(alpha/m)*(X.T@(X@theta-y))\n    return theta.flatten()")
