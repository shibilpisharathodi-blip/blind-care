from django.shortcuts import render
from track_blind.models import TrackBlind
# Create your views here.
def track_blind(request):
    obj =TrackBlind.objects.all()
    context = {
        'a': obj
    }
    return render(request,'track_blind/view_trackblind.html',context)
