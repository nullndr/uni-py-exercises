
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
    return "<empty>"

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
