import math
import numpy as np

def basic_calc():
    print("\n--- Basic Arithmetic ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    
    choice = input("Choose an operation (1-6): ")

    if choice in ['1', '2', '3', '4', '5']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1': print(f"Result: {num1 + num2}")
        elif choice == '2': print(f"Result: {num1 - num2}")
        elif choice == '3': print(f"Result: {num1 * num2}")
        elif choice == '4':
            if num2 == 0: print("Error: Division by zero!")
            else: print(f"Result: {num1 / num2}")
        elif choice == '5': print(f"Result: {num1 ** num2}")

    else:
        print("Invalid choice!")

def trig_calc():
    print("\n--- Trigonometric & HyperbolicFunctions ---")
    print("1. Sin | 2. Cos | 3. Tan")
    print("4. Sinh | 5. Cosh | 6. Tanh")
    choice = input("Choose a function (1-6): ")

    num = float(input("Enter the value (Note: Trig function use Radians): "))

    if choice == '1': print(f"Result: {math.sin(num)}")
    elif choice == '2': print(f"Result: {math.cos(num)}")
    elif choice == '3': print(f"Result: {math.tan(num)}")
    elif choice == '4': print(f"Result: {math.sinh(num)}")
    elif choice == '5': print(f"Result: {math.cosh(num)}")
    elif choice == '6': print(f"Result: {math.tanh(num)}")
    else : print("Invalid choice")

def matrix_calc():
    print("\n--- Matrix Operations (2x2 Example) ---")
    print("Enter elements for Matrix A:")
    a11 = float(input("A[1][1]: "))
    a12 = float(input("A[1][2]: "))
    a21 = float(input("A[2][1]: "))
    a22 = float(input("A[2][2]: "))
    A = np.array([[a11, a12], [a21, a22]])

    print("Enter elements for Matrix B:")
    b11 = float(input("B[1][1]: "))
    b12 = float(input("B[1][2]: "))
    b21 = float(input("B[2][1]: "))
    b22 = float(input("B[2][2]: "))
    B = np.array([[b11, b12], [b21, b22]])

    print("\n1. Matrix Addition")
    print("2. Matrix Multiplication")
    print("3. Determinant of A")
    choice = input("Choose matrix operation (1-3): ")

    if choice == '1':
        print("\nResult (A + B):\n", A+ B)
    elif choice == '2':
        print("\nResult (A * B):\n", np.dot(A, B))
    elif choice == '3':
        print("\nDeterminant of A:\n", np.linalg.det(A))
    else:
        print("Invalid choice!")

def main():
    while True:
        print("\n=========================")
        print("  SUPER MEGA CALCULATOR  ")
        print("=========================")
        print("1. Basic Arithmetic")
        print("2. Trigonometry / Hyperbolic")
        print("3. Matrix Operations")
        print("4. Exit")

        main_choice = input("Select a category (1-4): ")

        if main_choice == '1': basic_calc()
        elif main_choice == '2': trig_calc()
        elif main_choice == '3': matrix_calc()
        elif main_choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")

if __name__ == "__main__":
    main()            