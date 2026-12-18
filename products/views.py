from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .services.productService import productService
from django.http import JsonResponse
import json

@csrf_exempt
def store(request):
    if request.method == 'POST':
        
        name = request.POST.get("name")
        description = request.POST.get("description")
        price = request.POST.get("price") 
        keywords = request.POST.get("keywords")

        if not description:
            description = productService.generate_product_description(product_name=name,keywords=keywords)  # Generate description if not provided
        else:
            description = request.POST.get('description')  # Use the provided description if available
        
        from .models import Product
        product = Product(name=name, description=description, price=price)
        product.save()
        
        return JsonResponse({'message': 'Product created successfully'}, status=201)

    return JsonResponse({'error': 'Invalid request method'}, status=400)
    
 


