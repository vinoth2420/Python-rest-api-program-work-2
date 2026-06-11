from django.db import models

# Create your models here.


class ProductCategory(models.Model):
    Pcid = models.IntegerField(primary_key=True)
    Pcategory = models.CharField(max_length=100)

    
class Product(models.Model):
    Pid = models.IntegerField(primary_key=True)
    Pname = models.CharField(max_length=100)
    Pprice = models.FloatField()
    Prating = models.FloatField()
    Pcid = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    
   
