from django.shortcuts import render

# Create your views here.
def conditions(request):
    d = {'name':'dharma','age':18}
    return render(request,'conditions.html',d)
    
