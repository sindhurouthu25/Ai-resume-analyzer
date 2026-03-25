from django.shortcuts import render
from .models import Resume

def upload_resume(request):
    if request.method == 'POST':
        file = request.FILES['resume']
        Resume.objects.create(file=file)

    resumes = Resume.objects.all()
    return render(request, 'analyzer/upload.html', {'resumes': resumes})





request.FILES.get('resume')