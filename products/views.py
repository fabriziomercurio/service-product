from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

@csrf_exempt
def store(request):
    if request.method == 'POST':
        # 1. Converte la stringa JSON in un dizionario Python
        data = json.loads(request.body)
        
        # 2. Estrae i parametri title e description
        name = data.get("name")
        description = data.get("description")
        price = data.get("price")
        
        # 3. Salva nel database con l'ORM di Django
        # product = Product.objects.create(
        #     title=title,
        #     description=description
        # ) 

        from .models import Product
        product = Product(name=name, description=description, price=price)
        product.save()
        
        return JsonResponse({'message': 'Product created successfully'}, status=201)

    return JsonResponse({'error': 'Invalid request method'}, status=400)
    
 


