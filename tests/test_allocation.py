import unittest
from modules.allocation.engine import allocate
class Allocation(unittest.TestCase):
 def test_conservation(self):
    self.assertEqual(sum(allocate({"total":101,"shares":{"a":3333,"b":3333,"c":3334}})["allocations"].values()),101)
 def test_invalid(self):
    with self.assertRaises(ValueError): allocate({"total":1,"shares":{"a":99}})
