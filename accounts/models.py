# accounts/models.py

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

class CustomUserManager(BaseUserManager):
    def create_user(self, username, email, gender, phone, password=None):
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, gender=gender, phone=phone)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, gender, phone, password):
        user = self.create_user(username, email, gender, phone, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class CustomUser(AbstractBaseUser, PermissionsMixin):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15)
    profile_photo = models.ImageField(upload_to='profile_photo/', null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'gender', 'phone']

    def __str__(self):
        return self.username


# ------------------------------------------------------------------
# class Staff(models.Model):
#     ROLE_CHOICES = [
#         ('manager','Manager'),
#         ('delivery', 'Delivery Staff'),
       
#     ]

#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES)
#     phone = models.CharField(max_length=15)
#     joined_at = models.DateField(auto_now_add=True)
# ------------------------------------------------------------------


class StaffModel(models.Model):
    ROLE_CHOICES = [
        ('manager','Manager'),
        ('delivery', 'Delivery Staff'),
    ]

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15)
    joined_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

    