from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .services.productService import productService
from django.http import JsonResponse
import json

@csrf_exempt
def store(request):
    if request.method == 'POST':
        # 1. Converte la stringa JSON in un dizionario Python
        # data = json.loads(request.body) 
        
        # 2. Estrae i parametri title e description
        name = request.POST.get("name")
        description = request.POST.get("description")
        price = request.POST.get("price") 

        if not description:
            description = productService.generate_product_description(product_name=name)  # Generate description if not provided
        else:
            description = request.POST.get('description')  # Use the provided description if available
        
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
    
 


