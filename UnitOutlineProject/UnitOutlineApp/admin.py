from django.contrib import admin
from .models import Teacher, Unit, Class, AssessmentTask, UnitSnapshot

admin.site.register(Teacher)
admin.site.register(Unit)
admin.site.register(Class)
admin.site.register(AssessmentTask)
admin.site.register(UnitSnapshot)