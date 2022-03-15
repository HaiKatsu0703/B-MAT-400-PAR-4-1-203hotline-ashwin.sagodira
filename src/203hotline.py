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


def big_print_b():
    count = 4
    print("0 -> 0.000" + "\t", end = '')
    for i in range (1, 51):
        if i == count:
            print(str(i) + " -> %.3f" % (combinations(i, 4) * pow(2/i, 4) * 3/i))
            count += 5
        else:
            print(str(i) + " -> %.3f" % (combinations(i, 4) * pow(2/i, 4) * 3/i) + "\t", end = '')
    print()

def big_print_p():
    count = 4
    print("0 -> 0.000" + "\t", end = '')
    for i in range (1, 51):
        if i == count:
            print(str(i) + " -> %.3f" % 0)
            count += 5
        else:
            print(str(i) + " -> %.3f" % 0 + "\t", end = '')
    print()

def two_arg(comb, size):
    print(str(comb) + "-combinations of a set of size " + str(size) + ":")
    print(str(combinations(comb, size)))

def one_arg(nb):
    print("Binomial distribution: ")
    big_print_b()
    print("Overload: " + str(0) + "%")
    print("Computation time: " + str(0) + " ms")
    print()
    big_print_p()
    print("Poisson distribution: ")
    print("Overload: " + str(0) + "%")
    print("Computation time: " + str(0) + " ms")

def main(argv):
    if error(argv) == False:
        exit(84)
    arg = int(argv[1])
    draw = 17
    balls = 4
    t = combinations(draw, balls)
    res = t * (pow(2/draw, balls) * 3/draw)
    if len(argv) == 3:
        two_arg(int(argv[1]), int(argv[2]))
    else:
        one_arg(int(argv[1]))
    #print("%.3f" % res)

if (__name__ == "__main__"):
    main(sys.argv)