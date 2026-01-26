#! /usr/bin/env python

from strings import *
from tree import *
from counter import *
from matrix import *

def trees():
  t = build_tree((1, 
    (2, 
      (3, None, None),
      None),
    (4, None, None)))

  print(t)

  assert t.val == 1
  assert t.left.val == 2
  assert t.left.left.val == 3
  assert t.right.val == 4

  assert sum_tree(t) == 10
  assert sum_tree(t, 1) == 6

  t = build_tree((1, 
    (2, 
      (3, None, None), 
      None),
    (4, 
      (5, None, None),
      None)))

  print(t)

  assert sum_tree(t, 2) == 8

  t = build_tree((1, (2, (3, None, None), None), (4, None, None)))

  print(t)

  assert sum_tree(t, 2) == 3

  t = build_tree((1, 
    (2, 
      (3, 
        None, 
        (4, None, None)
      ),
      None), 
      (5, None, None)))

  print(t)

  assert sum_tree(t, 3) == 4

  assert tree_height(build_tree((1, None, None))) == 0
  assert tree_height(build_tree((1, 
    (2, 
      None,
      (3, None, None)), 
    None))) == 2
  assert tree_height(build_tree(
      (1, 
        (2, None, 
          (3, None, None)), 
        (4, None, 
          (5, None, 
            (6, 
              (7, None, None), 
              None))))
      )) == 4
    
  assert number_of_nodes(build_tree((0, None, None))) == 1
  assert number_of_nodes(build_tree((0, (1, None, None), None))) == 2
  assert number_of_nodes(build_tree((0, (1, None, None), (2, None, None)))) == 3
  assert number_of_nodes(build_tree((0, (1, (3, None, None), None), (2, None, None)))) == 4

def counter():
  c = Counter()
  assert c.incr() == 1
  assert c.decr() == 0
  assert c.decr() == -1
  assert c.reset() == 0

  c = Counter(5)
  c.incr()
  c.incr()
  c.incr()
  assert c.val == 8
  c.reset()
  assert c.val == 5

  c = Counter(-1)
  assert c.val == -1
  c.incr()
  c.incr()
  assert c.val == 1

def matrix():
  m = Matrix([0, 1, 2, 3], [0, 4, 5, 6], [0, 7, 8, 9])
  print(m)
  print(transpose(m))

def main():
  matrix()
  pass

if __name__ == "__main__":
  main()
