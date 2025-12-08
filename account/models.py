from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
#----------------------------------------------------------------------


#------------------------------Managers-------------------------------------
class AccountManager(BaseUserManager):
    def create_superuser(self, email, username, name, password, skill="chef"):
        account_superuser = self.model(email=email, username=username, name=name, skill=skill)
        account_superuser.is_superuser = True
        account_superuser.is_staff = True
        account_superuser.is_active = True
        account_superuser.set_password(password)
        account_superuser.save(using=self._db)
        return account_superuser
    
    def create_staff(self, email, username, name, password, skill="cook"):
        account_staff = self.model(email=email, username=username, name=name, skill=skill)
        account_staff.is_staff = True
        account_staff.is_active = True
        account_staff.set_password(password)
        account_staff.save(using=self._db)
        return account_staff
    
    def create_chef(self, email, username, name, password, skill="chef"):
        account_chef = self.model(email=email, username=username, name=name, skill=skill)
        account_chef.set_password(password)
        account_chef.is_active = True
        account_chef.save(using=self._db)
        return account_chef
    
    def create_cook(self, email, username, name, password, skill="cook"):
        account_cook = self.model(email=email, username=username, name=name, skill=skill)
        account_cook.set_password(password)
        account_cook.is_active = True
        account_cook.save(using=self._db)
        return account_cook
    
    def create_amateur(self, email, username, name, password, skill="amateur"):
        account_amateur = self.model(email=email, username=username, name=name, skill = skill)
        account_amateur.set_password(password)
        account_amateur.is_active = True
        account_amateur.save(using=self._db)
        return account_amateur
    
    def create_learner(self, email, username, name, password, skill="learner"):
        account_learner = self.model(email=email, username=username, name=name, skill=skill)
        account_learner.set_password(password)
        account_learner.is_active = True
        account_learner.save(using=self._db)
        return account_learner
    
    
    def create_user(self, email, username, password, name, skill=None):
        account_user = self.model(email=email, username=username, name=name, skill=skill)
        account_user.set_password(password)
        account_user.is_active = True
        account_user.save(using=self._db)
        return account_user
    
#------------------------------Account-------------------------------------------------

class Account(AbstractBaseUser):
    name = models.CharField(max_length=255)
    username = models.CharField(max_length=255, unique=True)
    email = models.EmailField(max_length=255, unique=True)
    skill = models.CharField(max_length=255, default="learner")
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    
    objects = AccountManager()
    
    
    def __str__(self):
        return self.username
    
    def has_perm(self, perm, obj=None):
        return self.is_superuser
    
    def has_module_perms(self, app_label):
        return True
    
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'name']