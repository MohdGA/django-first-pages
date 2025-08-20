from django.shortcuts import render

# Create your views here.
def home(request):
    context = {
        "title": "my App"
    }
    return render(request, 'home.html', context)

def about(request):
    context = {
        'name': 'App'
    }
    return render(request, 'about.html', context)