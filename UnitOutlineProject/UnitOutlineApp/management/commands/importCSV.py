import csv
from django.core.management import BaseCommand
from UnitOutlineApp.models import Class, Unit

class Command(BaseCommand):
    help = 'Import classes from a CSV file. Usage: --path <file.csv>'

    def add_arguments(self, parser):
        parser.add_argument('--path', type=str)

    def handle(self, *args, **kwargs):
        path = kwargs['path']
        count = 0
        with open(path, 'rt', encoding='utf-8-sig') as f:
            reader = csv.reader(f, dialect='excel')
            for row in reader:
                unit = Unit.objects.get(UnitCode=row[1])
                Class.objects.create(ClassName=row[0], Unit=unit)
                count += 1
        print('Added ' + str(count) + ' new classes!')