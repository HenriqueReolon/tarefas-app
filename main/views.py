from django.shortcuts import render

# Create your views here.

def home(request):
    """
    View to serve a blank HTML page.
    """
    return render(request, 'main/home.html')
