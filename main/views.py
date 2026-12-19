from django.shortcuts import render
from .models import Category, Items
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def list_view(request):
    items=Items.objects.all()
    return render(request, 'list.html', {'items': items})