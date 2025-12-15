from django.shortcuts import render, redirect
from .forms import SoilDataForm
from .models import SoilData

def moisture_status(value):
    if value < 30:
        return "Dry"
    elif value <= 70:
        return "Normal"
    else:
        return "Wet"

def add_soil_data(request):
    if request.method == "POST":
        form = SoilDataForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('history')
    else:
        form = SoilDataForm()

    return render(request, 'add_soil.html', {'form': form})

def history(request):
    data = SoilData.objects.all().order_by('-created_at')

    for d in data:
        d.status = moisture_status(d.moisture)

    return render(request, 'history.html', {'data': data})
