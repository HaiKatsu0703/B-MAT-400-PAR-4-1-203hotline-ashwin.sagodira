#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-203hotline-ashwin.sagodira [WSL: Ubuntu]
## File description:
## 203hotline
##

import math
import sys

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

def main(argv):
    if error(argv) == False:
        exit(84)

if (__name__ == "__main__"):
    main(sys.argv)