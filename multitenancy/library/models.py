from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group, Permission
# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('Poetry', 'Poetry'),
        ('Devotion', 'Devotion'),
        ('Biography', 'Biography'),
        ('Novel', 'Novel'),
        ('Apologetic', 'Apologetic'),
        ('Study Guide', 'Study Guide')
    ]
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    publication_date = models.DateField()
    pages = models.IntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    def __str__(self):
        return f"{self.title} - {self.author}"

class UserProfile(models.Model):
    ROLES = [
        ('Librarian', 'Librarian'),
        ('Member', 'Member')
    ]
    user = models.CharField(max_length=100)
    role = models.CharField(max_length=10, choices=ROLES, default="Member")

    def __str__(self):
        return f"{self.user} - {self.role}"


# --- Signal to create a user profile after a user is created ---
@receiver(post_save, sender = User)
def handle_user_save(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance, role = "Member")
        member_group = Group.objects.get(name = "Member")
        instance.groups.add(member_group)

    

