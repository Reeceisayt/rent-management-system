from django.db import models

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    house_number = models.CharField(max_length=20)
    phone_number = models.CharField(max_length=15)
    rent_amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def payment_status(self):
        if self.amount_paid <= 0:
            return "None"
        elif self.amount_paid < self.rent_amount:
            return "Half"
        else:
            return "Full"