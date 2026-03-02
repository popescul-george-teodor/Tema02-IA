import numpy as np


def main():
    seed = int(input("Seed="))
    np.random.seed(seed=seed)
    A = np.random.randint(10, size=(4, 3))
    B = np.random.randint(10, size=(3, 5))
    print("A=\n", A)
    print("B=\n", B)
    C = A @ B
    print("C=\n", C)
    print("Sum=", np.sum(C))
    print("Median on columns=", np.median(C, axis=0))
    print("Global max=", np.max(C))
    print("Bonus:")
    seed = int(input("Seed="))
    np.random.seed(seed=seed)
    M = np.random.randint(10, size=(3, 3))
    print("M=\n", M)
    print("M^-1=\n", np.linalg.inv(M))
    print("Determinant=", np.linalg.det(M))
    prodM = M @ np.linalg.inv(M)
    print("Product of M and its inverse=\n", prodM)
    print("Close to identity matrix:", np.allclose(prodM, np.eye(3)))


if __name__ == "__main__":
    main()
