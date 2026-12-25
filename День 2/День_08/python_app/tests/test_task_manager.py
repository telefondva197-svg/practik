import tempfile,unittest
from pathlib import Path
from task_manager import TaskManager
class ManagerTests(unittest.TestCase):
 def test_hash_operations_and_tags(self):
  m=TaskManager(auto_save=False); m.add_task("A",1,1,["x"]); m.add_task("B",2,2,["x"])
  self.assertEqual({t.id for t in m.find_by_tag("x")},{1,2})
  self.assertTrue(m.complete_task(1)); self.assertTrue(m.get_task(1).completed)
  self.assertTrue(m.remove_task(1)); self.assertEqual([t.id for t in m.find_by_tag("x")],[2])
 def test_batch_persistence(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"tasks.json"; m=TaskManager(p,False); m.add_task("saved",1,5,["persist"])
   self.assertFalse(p.exists()); m.flush(); n=TaskManager(p); n.load()
   self.assertEqual(n.get_task(5).title,"saved")
 def test_duplicate(self):
  m=TaskManager(auto_save=False); m.add_task("A",1,1)
  with self.assertRaises(ValueError): m.add_task("B",1,1)
if __name__=="__main__": unittest.main()
