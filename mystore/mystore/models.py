from django.db import models

# Create your models here.
class Product(models.Model):
    CAT=((1,"Shoes"),(2,"Shirts"),(3,"Watches"))
    pname=models.CharField(max_length=50,verbose_name="Product Name")
    price=models.FloatField(verbose_name="Price")
    description=models.TextField(max_length=500,verbose_name="Description")
    category=models.IntegerField(choices=CAT,verbose_name="Category")
    is_active=models.BooleanField(default=True,verbose_name="IS_Available")
    pimage=models.ImageField(upload_to='images')

    def __str__(self):
        return self.pname
