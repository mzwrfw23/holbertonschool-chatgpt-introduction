#!/usr/bin/python3
import sys


def factorial(n):
    """
    Function description:
        Computes the factorial of a non-negative integer using recursion.

    Parameters:
        n (int): The non-negative integer whose factorial is calculated.

    Returns:
        int: The factorial of n (n! = n * (n-1) * ... * 1), or 1 if n is 0.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)


f = factorial(int(sys.argv[1]))
print(f)
