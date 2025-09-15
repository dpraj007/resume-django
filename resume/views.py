from django.conf import settings
from django.shortcuts import render
def resume_view(request):
    context = {"resume": settings.RESUME_DATA}
    return render(request, "resume/resume.html", context)