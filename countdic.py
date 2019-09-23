#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# 2015-09-16
# 

import bashdict

def main():
    c = 0
    for pod in bashdict.d:
        c += len(bashdict.d[pod])
        print c
    return 0

if __name__ == '__main__':
    main()

