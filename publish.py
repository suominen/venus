#!/usr/bin/env python
"""
Main program to run just the splice portion of planet
"""

from __future__ import absolute_import
from __future__ import print_function
import os.path
import sys
from planet import publish, config

if __name__ == '__main__':

    if len(sys.argv) == 2 and os.path.isfile(sys.argv[1]):
        config.load(sys.argv[1])
        publish.publish(config)
    else:
        print("Usage:")
        print("  python %s config.ini" % sys.argv[0])
