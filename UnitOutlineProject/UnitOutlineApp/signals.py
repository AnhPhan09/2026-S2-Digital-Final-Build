from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from .models import Class, Unit, AssessmentTask
import json

@receiver(post_save, sender=Class)
def auto_populate_class(sender, instance, created, **kwargs):
    if created:
        unit = instance.Unit
        if not unit.assessmenttask_set.exists():
            AssessmentTask.objects.create(
                Unit=unit,
                TaskName='Assignment 1',
                Weight=50
            )

@receiver(pre_save, sender=Unit)
def snapshot_unit(sender, instance, **kwargs):
    if instance.pk:
        try:
            old = Unit.objects.get(pk=instance.pk)
            from .models import UnitSnapshot
            UnitSnapshot.objects.create(
                Unit=instance,
                Data=json.dumps({
                    'UnitName': old.UnitName,
                    'Description': old.Description,
                })
            )
        except Unit.DoesNotExist:
            pass