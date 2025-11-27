from django.shortcuts import render

# Create your views here.
def hands_interaction(request):
    return render(request, "index.html")