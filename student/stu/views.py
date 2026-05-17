from django.shortcuts import render

def index(request):
    context = {
        'name': 'АХА ХАХА' ,
        'group': 'И/24' ,
        'language': 'no' ,
        'greeting': 'Здрасте, мой первый проект' ,
    }
    return render(request, 'stu/index.html', context)

def about(request):
    reason = "просто так."
    return render(request, 'student/about.html', {'reason': reason})