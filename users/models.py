from django.utils import timezone
from django.core.validators import RegexValidator
from django.db import models
from django.contrib.auth.models import User
CHOICES= [
    ('M', 'male'),
    ('F', 'female'),
    ('O', 'prefer not to say'),
]


phone_validator = RegexValidator(
    regex=r'^(?:\+91[\-\s]?|0)?[6-9]\d{9}$',
    message='Enter a valid phone number.',
    code='invalid_phone'
)


class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=15, unique=True, validators=[phone_validator],blank=True,null=True)
    gender = models.CharField(choices=CHOICES, blank=True, max_length=1)
    location = models.CharField(max_length=100, blank=True)
    job_title = models.CharField(max_length=100, blank=True)
    company = models.CharField(max_length=100, blank=True)
    image=models.ImageField(default='profile.png',upload_to='profile_pictures/')
    created_at = models.DateTimeField(default=timezone.now)
