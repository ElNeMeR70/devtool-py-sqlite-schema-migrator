import unittest
from core import diff_schemas

class TestSqliteDiff(unittest.TestCase):
    def test_add_col_and_table(self):
        d = diff_schemas("CREATE TABLE t1 (id INT PRIMARY KEY);", "CREATE TABLE t1 (id INT PRIMARY KEY, bio TEXT); CREATE TABLE t2 (id INT PRIMARY KEY);")
        self.assertTrue(any("ALTER TABLE t1 ADD COLUMN bio" in s for s in d["up_migrations"]))
        self.assertTrue(any("CREATE TABLE t2" in s for s in d["up_migrations"]))

if __name__ == "__main__":
    unittest.main()
