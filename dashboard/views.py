
from django.shortcuts import render

def home(request):
    context = {
        "total_users": 120,
        "total_sales": 45000,
        "total_orders": 85,
        "products": 34
    }
    return render(request, "dashboard/home.html", context)