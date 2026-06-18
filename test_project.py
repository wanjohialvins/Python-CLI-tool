import os
import json
import unittest
from unittest.mock import patch, mock_open

from models.person import Person
from models.user import User
from models.project import Project
from models.task import Task
from utils import storage

class TestModels(unittest.TestCase):

    def setUp(self):
        # Clear registries before each test
        User.clear_registry()
        Project.clear_registry()
        Task.clear_registry()

    def test_person_validation(self):
        # Valid name
        p = Person("Eragon Devs", "eragondevs@gmail.com")
        self.assertEqual(p.name, "Eragon Devs")
        self.assertEqual(p.email, "eragondevs@gmail.com")

        # Invalid name raises error
        with self.assertRaises(ValueError):
            p.name = ""
        with self.assertRaises(ValueError):
            p.name = "   "

        # Invalid email format raises error
        with self.assertRaises(ValueError):
            p.email = "invalidemail"
        with self.assertRaises(ValueError):
            p.email = "eragondevsgmail"

    def test_user_inheritance_and_ids(self):
        u1 = User("Alvins", "alvins@gmail.com")
        u2 = User("Bob")

        self.assertIsInstance(u1, Person)
        self.assertEqual(u1.id, 1)
        self.assertEqual(u2.id, 2)

        # Retrieve all
        self.assertEqual(len(User.get_all()), 2)

        # Lookup
        self.assertEqual(User.find_by_id(1), u1)
        self.assertEqual(User.find_by_name("alvins"), u1)
        self.assertIsNone(User.find_by_name("Charlie"))

    def test_user_serialization(self):
        u = User("David", "david@gmail.com", id=10)
        self.assertEqual(u.id, 10)

        data = u.to_dict()
        self.assertEqual(data["id"], 10)
        self.assertEqual(data["name"], "David")
        self.assertEqual(data["email"], "david@gmail.com")

        u_from = User.from_dict(data)
        self.assertEqual(u_from.id, 10)
        self.assertEqual(u_from.name, "David")
        self.assertEqual(u_from.email, "david@gmail.com")

    def test_project_attributes_and_lookups(self):
        u = User("Alvins", "alvins@gmail.com")
        p1 = Project(user_id=u.id, title="Wantam", description="A tool", due_date="2026-06-30")
        p2 = Project(user_id=u.id, title="Web Project")

        self.assertEqual(p1.id, 1)
        self.assertEqual(p2.id, 2)
        self.assertEqual(p1.user_id, u.id)
        
        # Test validations
        with self.assertRaises(ValueError):
            p1.title = ""

        # Test registries and lookups
        self.assertEqual(len(Project.get_all()), 2)
        self.assertEqual(Project.find_by_id(1), p1)
        self.assertEqual(Project.find_by_title("web project"), p2)
        
        # Test lookup by user (one-to-many relationship User -> Projects)
        user_projects = Project.find_by_user(u.id)
        self.assertIn(p1, user_projects)
        self.assertIn(p2, user_projects)

    def test_task_attributes_and_lookups(self):
        p = Project(user_id=1, title="Wantam")
        t1 = Task(project_id=p.id, title="Dethrone")
        t2 = Task(project_id=p.id, title="Write tests", assigned_to=5)

        self.assertEqual(t1.status, "Pending")
        self.assertEqual(t2.assigned_to, 5)

        # Set status validation
        t1.status = "Complete"
        self.assertEqual(t1.status, "Complete")
        with self.assertRaises(ValueError):
            t1.status = "In Progress"

        # Search / registries
        self.assertEqual(len(Task.get_all()), 2)
        self.assertEqual(Task.find_by_id(1), t1)
        
        # Test lookup by project (one-to-many relationship Project -> Tasks)
        project_tasks = Task.find_by_project(p.id)
        self.assertIn(t1, project_tasks)
        self.assertIn(t2, project_tasks)

        # Test lookup by assignee
        assigned_tasks = Task.find_by_assigned_user(5)
        self.assertEqual(assigned_tasks, [t2])

    @patch("builtins.open", new_callable=mock_open, read_data="[]")
    @patch("os.path.exists", return_value=True)
    def test_storage_load_empty(self, mock_exists, mock_file):
        storage.load_data()
        self.assertEqual(len(User.get_all()), 0)
        self.assertEqual(len(Project.get_all()), 0)
        self.assertEqual(len(Task.get_all()), 0)

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists", return_value=True)
    def test_storage_save(self, mock_exists, mock_file):
        u = User("Alvins", "alvins@gmail.com")
        p = Project(user_id=u.id, title="Wantam")
        t = Task(project_id=p.id, title="Dethrone")

        storage.save_data()
        self.assertTrue(mock_file.called)

if __name__ == "__main__":
    unittest.main()
