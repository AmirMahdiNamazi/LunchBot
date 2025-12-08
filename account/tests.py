from django.test import TestCase
from account.models import Account

class AccountManagerTestCase(TestCase):
    def setUp(self):
        self.manager = Account.objects
    def test_create_superuser(self):
        superuser = self.manager.create_superuser(
            email="admin@example.com",
            password="adminpass",
            username="admin",
            name="Admin User",
            skill="chef"
        )
        self.assertTrue(superuser.is_superuser)
        self.assertTrue(superuser.is_staff)
        self.assertTrue(superuser.is_active)
        self.assertEqual(superuser.email, "admin@example.com")
        self.assertEqual(superuser.username, "admin")
        self.assertEqual(superuser.name, "Admin User")
        self.assertTrue(superuser.check_password("adminpass"))
        self.assertEqual(superuser.skill, "chef")
        
    def test_create_staff(self):
        staff = self.manager.create_staff(
            email="staff@example.com",
            password="staffpass",
            username="staff",
            name="Staff User",
            skill="cook"
        )
        self.assertTrue(staff.is_staff)
        self.assertTrue(staff.is_active)
        self.assertEqual(staff.email, "staff@example.com")
        self.assertEqual(staff.username, "staff")
        self.assertEqual(staff.name, "Staff User")
        self.assertTrue(staff.check_password("staffpass"))
        self.assertEqual(staff.skill, "cook")
        
    def test_create_chef(self):
        chef = self.manager.create_chef(
            email="chef@example.com",
            password="chefpass",
            username="chef",
            name="Chef User",
            skill="chef"
        )
        self.assertTrue(chef.is_active)
        self.assertEqual(chef.email, "chef@example.com")
        self.assertEqual(chef.username, "chef")
        self.assertEqual(chef.name, "Chef User")
        self.assertTrue(chef.check_password("chefpass"))
        self.assertEqual(chef.skill, "chef")
        
    def test_create_cook(self):
        cook = self.manager.create_cook(
            email="cook@example.com",
            password="cookpass",
            username="cook",
            name="Cook User",
            skill="cook"
        )
        self.assertTrue(cook.is_active)
        self.assertEqual(cook.email, "cook@example.com")
        self.assertEqual(cook.username, "cook")
        self.assertEqual(cook.name, "Cook User")
        self.assertTrue(cook.check_password("cookpass"))
        self.assertEqual(cook.skill, "cook")
        
    def test_create_amateur(self):
        amateur = self.manager.create_amateur(
            email="amateur@example.com",
            password="amateurpass",
            username="amateur",
            name="Amateur User",
        )
        self.assertTrue(amateur.is_active)
        self.assertEqual(amateur.email, "amateur@example.com")
        self.assertEqual(amateur.username, "amateur")
        self.assertEqual(amateur.name, "Amateur User")
        self.assertTrue(amateur.check_password("amateurpass"))
        self.assertEqual(amateur.skill, "amateur")
    
    def test_create_learner(self):
        learner = self.manager.create_learner(
            email="learner@example.com",
            password="learnerpass",
            username="learner",
            name="Learner User",
        )
        self.assertTrue(learner.is_active)
        self.assertEqual(learner.email, "learner@example.com")
        self.assertEqual(learner.username, "learner")
        self.assertEqual(learner.name, "Learner User")
        self.assertTrue(learner.check_password("learnerpass"))
        self.assertEqual(learner.skill, "learner")
        
    def test_create_user(self):
        user = self.manager.create_user(
            email="user@example.com",
            password="userpass",
            username="user",
            name="Normal User",
            skill="normal"
        )
        self.assertTrue(user.is_active)
        self.assertEqual(user.email, "user@example.com")
        self.assertEqual(user.username, "user")
        self.assertEqual(user.name, "Normal User")
        self.assertTrue(user.check_password("userpass"))
        self.assertEqual(user.skill, "normal")

#----------------------------------------------------------------------


        
