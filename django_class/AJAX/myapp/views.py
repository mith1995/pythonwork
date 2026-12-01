from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Product, Country, State, City
from django.core import serializers
import json

def ajax(request):
    return render(request, 'myapp/index.html')

def test(request):
    search = request.GET['q']
    # if search == 'electric':
    #     html = '<ul><li>TV</li><li>Refeigrator</li><li>Iron</li><li>Mobile</li></ul>'
    # else:
    #     html = '<p>No Data Found</p>'

    products = Product.objects.filter(name__istartswith=search)
    html = '<ul>'
    for product in products:
        print(product.name)
        html += f'<li>{product.name}</li>'
    html += '</ul>'
    return HttpResponse(html)

def countries(request):
    countries = Country.objects.all()
    data_string = serializers.serialize('json', countries)
    final_data = json.loads(data_string)
    print(countries)
    return JsonResponse({'countries': final_data}, safe=False)