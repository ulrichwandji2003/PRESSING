from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login
from django.http import HttpResponse


def couverture(request):
    return render(request, "couverture/couverture.html")



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from cinetpay_sdk.s_d_k import Cinetpay
import random
import json
import requests

@csrf_exempt
def init_payment(request):
    if request.method == "POST":
        payload = {
            "apikey": "17680790006817e2ec364763.78554948",
            "site_id": "105894088",
            "transaction_id": str(random.randint(1, 100000000)),
            "amount":1000,
            "currency": "XAF",
            "mode": 'PRODUCTION',
            "alternative_currency": "",
            "description": "TEST INTEGRATION",
            "customer_id": "172",
            "customer_name": "KOUADIO",
            "customer_surname": "Francisse",
            "customer_email": "harrissylver@gmail.com",
            "customer_phone_number": "+225004315545",
            "customer_address": "Antananarivo",
            "customer_city": "Antananarivo",
            "customer_country": "CM",
            "customer_state": "CM",
            "customer_zip_code": "065100",
            "notify_url": "https://127.0.0.1:8000/payment/notify",
            # "return_url": "http://127.0.0.1:8000/payment/return",
            "channels": "ALL",
            "lang": "FR",
        }

        headers = {
            'Content-Type': 'application/json'
        }

        # Envoi de la requête vers CinetPay
        response = requests.post(
            'https://api-checkout.cinetpay.com/v2/payment',
            headers=headers,
            data=json.dumps(payload)
        )

        print("Réponse CinetPay:", response.status_code, response.text)

        # Traitement de la réponse
        if response.status_code == 200:
            result = response.json()
            if result.get('code') == '201':
                # Redirection vers l'URL de paiement
                print("*************************************************************")
                return redirect(result['data']['payment_url'])
                
            else:
                
                return JsonResponse({'error': result.get('message')})
        else:
            return JsonResponse({'error': 'Erreur de communication avec CinetPay'})
    return render(request, "paiement/payer.html")
    

def notify(request):
    
    return HttpResponse("Notification traitée")



def retour(request):
    return render(request, "paiement/retour.html")