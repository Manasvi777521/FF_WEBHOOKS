import unittest
def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def multiply(a,b):
  return a*b
class TestCalculator(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(40,10),50)
  def test_subtract(self):
    self.assertEqual(subtract(40,10),30)
  def test_multiply(self):
    self.assertEqual(multiply(5,4),20)
if __name__=="__main__":
  print("student calculator")
  print("addition",add(20,10))
  print("subtraction",subtract(40,10))
  print("multiplication",multiply(5,4))
  print("\n excuting automated tests \n")
unittest.main(argv=["first-arg-is-ignored"],exit=False)
