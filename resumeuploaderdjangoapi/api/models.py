from django.db import models

# Create your models here.

STATE_CHOICE = (
    ('Uttar Pradesh','Uttar Pradesh'),
    ('West Bengal','West Bengal'),
    ('Himachal','Himachal'),
)

class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    dob = models.DateField()
    state = models.CharField(choices=STATE_CHOICE,max_length=50)
    gender = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    pimage = models.ImageField(upload_to='pimages',blank=True)
    rdoc = models.FileField(upload_to='rdocs',blank=True)
    
