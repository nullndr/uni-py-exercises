
class Tree:
  def __init__(self, val, left=None, right=None):
    self.val = val
    self.left = left
    self.right = right
  
  def __repr__(self):
    return f"({self.val} {self.__print_leaf(self.left)} {self.__print_leaf(self.right)})"

  def __print_leaf(self, leaf):
    if leaf:
      return f"{leaf}"
    return "_"

  def is_leaf(self):
    return self.left == None and self.right == None

def build_tree(args):
  if args == None: 
    return None

  if not isinstance(args, tuple):
    raise RuntimeError("Invalid argument")

  if len(args) != 3:
    raise RuntimeError("Invalid number of parameters in the tuple")

  value, right, left = args 

  if (not isinstance(right, tuple) and right != None) or (not isinstance(left, tuple) and left != None):
    raise RuntimeError("Nodes must be tuples")

  return Tree(value, build_tree(right), build_tree(left))

def sum_tree(t, deep_level=None):
  if t == None:
    return 0

  if deep_level == None:
    left_val = 0 if t.left == None else sum_tree(t.left)
    right_val = 0 if t.right == None else sum_tree(t.right)
    return t.val + left_val + right_val

  if deep_level == 0:
    return t.val

  left_val = sum_tree(t.left, deep_level - 1)
  right_val = sum_tree(t.right, deep_level - 1)
  return left_val + right_val

def tree_height(t):
  if t == None:
    return 0

  if t.left == None and t.right == None:
    return 0

  return 1 + max(tree_height(t.left), tree_height(t.right))

def number_of_nodes(t):
  if t == None:
    return 0
  
  if t.left == None and t.right == None:
    return 1

  return 1 + number_of_nodes(t.left) + number_of_nodes(t.right)
