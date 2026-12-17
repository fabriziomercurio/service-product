from django.test import TestCase, Client
from .models import Product
import json

# Create your tests here. 
class ProductStoreViewTest(TestCase): 
    def setUp(self): 
        # client setUp 
        self.client = Client(); 
        self.url = '/api/product/store/' 

    def test_store_creates_product_successfully(self):  
        payload = {
            "name": "Prodotto Test",
            "description": "Questa è una descrizione di prova",
            "price": 19.99
        } 

        response = self.client.post(
            self.url,
            data=json.dumps(payload),
            content_type='application/json'
        ) 

        self.assertEqual(response.status_code, 201)
        
        # message json attended
        response_data = json.loads(response.content)
        self.assertEqual(response_data.get('message'), 'Product created successfully')

        # has product been really saved in db? 
        self.assertEqual(Product.objects.count(), 1)
        created_product = Product.objects.first()
        self.assertEqual(created_product.name, "Prodotto Test")
        self.assertEqual(float(created_product.price), 19.99)
    
    def test_store_invalid_method_returns_400(self):
        response = self.client.get(self.url)
        
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertEqual(response_data.get('error'), 'Invalid request method')

    
