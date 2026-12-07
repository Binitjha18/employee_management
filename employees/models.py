from django.db import models


class Department(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Employee(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(
        max_length=150,
        unique=True
    )

    phone = models.CharField(max_length=15)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="employees"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name