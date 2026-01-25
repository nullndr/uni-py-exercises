#! /usr/bin/env python

from strings import *
from tree import *

def main():

  t = build_tree((1, (2, (3, None, None), None), (4, None, None)))

  print(t)

  assert t.val == 1
  assert t.left.val == 2
  assert t.left.left.val == 3
  assert t.right.val == 4

  pass

if __name__ == "__main__":
  main()
