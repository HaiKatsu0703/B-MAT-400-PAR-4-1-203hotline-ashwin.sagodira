#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-203hotline-ashwin.sagodira [WSL: Ubuntu]
## File description:
## 203hotline
##

import math
import sys

def permutation(nbr):
    res = 1
    for i in range(nbr, 0, -1):
        res *= i
    return res

def combinations(nbr, k):
    return permutation(nbr) // (permutation(k) * permutation(nbr - k))

def b_experiment(nbr, k):
    res = (combinations(nbr, k) * pow(1/6, k)) * pow(5/6, nbr - k)
    return res

def is_number(argv):
    numbers = "0123456789"
    count = 0;

    for i in range(0, len(argv)):
        for j in range(0, len(numbers)):
            if (argv[i] == numbers[j]):
                count += 1
        if count == 0:
            return 84
        count = 0
    return 0

def error(argv):
    if (len(argv) != 3 and len(argv) != 2):
        print("Wrong number of arguments")
        return False
    for i in range (1, len(argv)):
        if is_number(argv[i]) == 84 or int(argv[i]) <= 0:
            print("Wrong arguments")
            return False
    return True


def big_print():
    count = 4
    for i in range (0, 51):
        if i == count:
            print(str(i) + " -> " + str(round(combinations(i, 180) * pow((2/5), 4) * 3/5, 3)))
            count += 5
        else:
            print(str(i) + " -> " + str(round(combinations(i, 180) * pow((2/5), 4) * 3/5, 3)) + "\t", end = '')

def two_arg(comb, size):
    print(str(comb) + "-combinations of a set of size " + str(size) + ":")
    print(str(combinations(comb, size)))

def one_arg(nb):
    print("Binomial distribution: ")
    big_print()
    print("Overload: " + str(0) + "%")
    print("Computation time: " + str(0) + " ms")
    print()
    big_print()
    print("Poisson distribution: ")
    print("Overload: " + str(0) + "%")
    print("Computation time: " + str(0) + " ms")

def main(argv):
    if error(argv) == False:
        exit(84)
    #t = combinations(100, 18)
    #res = t * (pow((2/19), 180) * 3/19)
    if len(argv) == 3:
        two_arg(int(argv[1]), int(argv[2]))
    else:
        one_arg(int(argv[1]))


if (__name__ == "__main__"):
    main(sys.argv)