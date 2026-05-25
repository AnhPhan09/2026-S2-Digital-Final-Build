from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Unit, UnitSnapshot
from .forms import UnitForm, TaskFormSet
import json

def index(request):
    units = Unit.objects.values()
    return render(request, 'UnitOutlineApp/index.html', {'units': units})

def edit_unit(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    classes = unit.class_set.all()

    if request.method == 'POST':
        form = UnitForm(request.POST, instance=unit)
        formset = TaskFormSet(request.POST, instance=unit)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            return redirect('index')
    else:
        form = UnitForm(instance=unit)
        formset = TaskFormSet(instance=unit)

    return render(request, 'UnitOutlineApp/edit_unit.html', {
        'form': form,
        'formset': formset,
        'unit': unit,
        'classes': classes,
    })

def add_unit(request):
    if request.method == 'POST':
        form = UnitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = UnitForm()
    return render(request, 'UnitOutlineApp/add_unit.html', {'form': form})

def version_history(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    snapshots = UnitSnapshot.objects.filter(Unit=unit).order_by('-CreatedAt')
    return render(request, 'UnitOutlineApp/version_history.html', {
        'unit': unit,
        'snapshots': snapshots,
    })

def preview_unit(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    if request.method == 'POST':
        formset = TaskFormSet(request.POST, instance=unit)
        tasks = []
        if formset.is_valid():
            for f in formset:
                if f.cleaned_data and not f.cleaned_data.get('DELETE'):
                    tasks.append(f.cleaned_data)
        preview_data = {
            'UnitName': request.POST.get('UnitName', unit.UnitName),
            'UnitCode': request.POST.get('UnitCode', unit.UnitCode),
            'Description': request.POST.get('Description', unit.Description),
            'tasks': [
                {
                    'TaskName': t.get('TaskName', ''),
                    'DueDate': str(t.get('DueDate', '')) if t.get('DueDate') else '',
                    'Weight': t.get('Weight', ''),
                }
                for t in tasks
            ]
        }
        return JsonResponse(preview_data)
    return JsonResponse({'error': 'POST required'}, status=400)

def restore_snapshot(request, snapshot_id):
    snapshot = get_object_or_404(UnitSnapshot, pk=snapshot_id)
    unit = snapshot.Unit

    if request.method == 'POST':
        try:
            data = json.loads(snapshot.Data)
            fields = {
                'UnitName': data.get('UnitName', unit.UnitName),
                'Description': data.get('Description', unit.Description),
            }
            Unit.objects.filter(pk=unit.pk).update(**fields)
        except (json.JSONDecodeError, KeyError):
            pass
        return redirect('version_history', unit_id=unit.pk)

    return render(request, 'UnitOutlineApp/confirm_restore.html', {
        'snapshot': snapshot,
        'unit': unit,
    })