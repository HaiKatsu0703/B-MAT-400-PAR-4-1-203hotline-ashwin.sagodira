#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-203hotline-ashwin.sagodira [WSL: Ubuntu]
## File description:
## 203hotline
##

import math
import sys
import time as tm

def permutation(nbr):
    res = 1
    for i in range(nbr, 0, -1):
        res *= i
    return res


def combinations(nbr, k):
    return permutation(nbr) // (permutation(k) * permutation(nbr - k))


def b_experiment(nbr, k):
    test = nbr / 28800.0
    res = (combinations(3500, k) * test**k) * (1 - test)**(3500 - k)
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
    if len(argv) == 3:
        if int(argv[1]) < 0 or int(argv[2]) < 0:
            return False
    if len(argv) == 2:
        if int(argv[1]) < 0:
            return False
    return True


def big_print_b(time):
    count = 4
    overload = 0.0
    start_time = tm.time()

    for i in range (0, 51):
        res = b_experiment(time, i)
        if i == count:
            print(str(i) + " -> %.3f" % res)
            count += 5
        elif i != 50:
            print(str(i) + " -> %.3f" % res + "\t", end = '')
        if i == 50:
            print(str(i) + " -> %.3f" % res)
        if i > 25:
            overload += res
    end_time = tm.time()

    print("Overload: %.1f" % (overload * 100) + "%")
    print("Computation time: %.2f" % ((end_time - start_time) * 1000) + " ms\n")


def big_print_p(nbr):
    count = 4
    test = ((nbr / 3600.0) * 3500) / 8
    overload = 0.0
    start_time = tm.time()

    for i in range (0, 51):
        res = (math.exp(-test) * test**i) / permutation(i)
        if i == count:
            print(str(i) + " -> %.3f" % res)
            count += 5
        elif i != 50:
            print(str(i) + " -> %.3f" % res + "\t", end = '')
        if i == 50:
            print(str(i) + " -> %.3f" % res)
        if i > 25:
            overload += res
    end_time = tm.time()

    print("Overload: %.1f" % (overload * 100) + "%")
    print("Computation time: %.2f" % ((end_time - start_time) * 1000) + " ms")


def two_arg(comb, size):
    print(str(size) + "-combinations of a set of size " + str(comb) + ":")
    print(str(combinations(comb, size)))


def one_arg(nb):
    print("Binomial distribution:")
    big_print_b(nb)
    print("Poisson distribution:")
    big_print_p(nb)


def main(argv):
    if error(argv) == False:
        exit(84)
    if len(argv) == 3:
        two_arg(int(argv[1]), int(argv[2]))
    else:
        one_arg(int(argv[1]))


if (__name__ == "__main__"):
    main(sys.argv)