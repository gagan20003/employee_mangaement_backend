from djongo import models

class Employee(models.Model):
    # Using djongo's ArrayField for the skills list
    employee_id = models.CharField(max_length=20, unique=True, primary_key=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.IntegerField()
    joining_date = models.DateField()
    skills = models.JSONField() # Use JSONField for flexible arrays in modern Djongo/Django

    def __str__(self):
        return self.name

    class Meta:
        # This tells Django what to name the collection in MongoDB
        db_table = 'employees'