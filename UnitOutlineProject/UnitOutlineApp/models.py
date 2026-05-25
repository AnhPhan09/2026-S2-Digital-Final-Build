from django.db import models
import json as _json

class Teacher(models.Model):
    Name = models.CharField(max_length=25)
    Area = models.CharField(max_length=30)

class Unit(models.Model):
    UnitCode = models.CharField(max_length=10)
    UnitName = models.CharField(max_length=100)
    Description = models.TextField(blank=True)

class Class(models.Model):
    Unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    ClassName = models.CharField(max_length=20)
    Teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)

class AssessmentTask(models.Model):
    Unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    TaskName = models.CharField(max_length=100)
    DueDate = models.DateField(null=True, blank=True)
    Weight = models.IntegerField()

class UnitSnapshot(models.Model):
    Unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    Data = models.TextField()
    CreatedAt = models.DateTimeField(auto_now_add=True)

    @property
    def parsed_name(self):
        try:
            return _json.loads(self.Data).get('UnitName', '')
        except Exception:
            return self.Data

    @property
    def parsed_desc(self):
        try:
            return _json.loads(self.Data).get('Description', '')
        except Exception:
            return ''