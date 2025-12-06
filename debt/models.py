from django.db import models

class debts(models.Model):
    id=models.AutoField(primary_key=True)
    user=models.CharField(max_length=30,default="")
    owes=models.CharField(max_length=20,default="")
    amount=models.CharField(max_length=100,default="")
    currency=models.CharField(max_length=5,default="")
    name=models.CharField(max_length=50,default="")
    reason=models.CharField(max_length=400,default="")
    intial_amount=models.CharField(max_length=100,default="")
    remaining_amount=models.CharField(max_length=100,default="")
    date=models.DateField(auto_now=True)
    