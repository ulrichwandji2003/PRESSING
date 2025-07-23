from random import random
from django.shortcuts import *
import requests
from AUTH.models import UserProfile
from django.contrib.auth.models import User
from .models import Donation, Repassage, Blanchissage
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from cinetpay_sdk.s_d_k import Cinetpay
import json
from django.db.models import Sum
from django.db.models import Q
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def dashboard(request):

    dashboard = UserProfile.objects.all()
    repass = Repassage.objects.all()
    blan = Blanchissage.objects.all()
    lavage = Donation.objects.all()


    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        lavage = Donation.objects.filter(
            Q(name__icontains=recherche_term) | 
            Q(code_unique__icontains=recherche_term)
        )
        repass = Repassage.objects.filter(
            Q(name__icontains=recherche_term) | 
            Q(code_unique__icontains=recherche_term)
        )
        blan = Blanchissage.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        repass = Repassage.objects.all()
        blan = Blanchissage.objects.all()
        lavage = Donation.objects.all()

    total_donation = Donation.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_repassage = Repassage.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_blanchissage = Blanchissage.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_general = total_donation + total_repassage + total_blanchissage
    
    nb_clients = User.objects.count() 

    nb_donations = Donation.objects.count()
    nb_repassages = Repassage.objects.count()
    nb_blanchissages = Blanchissage.objects.count()
    nb_total= nb_donations + nb_repassages + nb_blanchissages

    donation_waiting = Donation.objects.filter(statut="En File d'Attente").count()
    repassage_waiting = Repassage.objects.filter(statut="En File d'Attente").count()
    blanchissage_waiting = Blanchissage.objects.filter(statut="En File d'Attente").count()
    total_waiting = donation_waiting + repassage_waiting + blanchissage_waiting


    context = {
        'total_waiting': total_waiting,
        'nb_clients': nb_clients,
        'total_general': total_general,
        # 'dashboard' : dashboard,
        'nb_total' : nb_total,
        'repass' : repass,
        'blan' : blan,
        'lavage' : lavage,  
    }
    return render(request, "dashboard/dashboard.html",context)


@login_required
def dashboard_client(request):
    if request.user.is_authenticated:
        pro = Donation.objects.filter(utilisateur=request.user)
        repass = Repassage.objects.filter(utilisateur=request.user)
        blanch = Blanchissage.objects.filter(utilisateur=request.user)
        context = {
            'pro': pro,
            'repass': repass,
            'blanch': blanch,
        }
        return render(request, "dashboard/dashboard_client.html", context)
    else:
        return redirect('login')  # Redirige vers la page de connexion si non authentifié


@login_required
def formulaire(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        pickup = request.POST.get('pickup')
        clothing_types_list = request.POST.getlist('clothingType') 
        clothing_types_str = ','.join(clothing_types_list) 
        condition = request.POST.get('condition')
        quantity = request.POST.get('quantity')
        description = request.POST.get('description')
        photos = request.FILES.get('photos') 
        service = request.POST.get('service')
        consent = request.POST.get('consent') == 'on'
        prix = request.POST.get('prix_total')
        code_unique = generer_code_unique('L')  # Génère le code
         

        donation = Donation(
            utilisateur=request.user,  # Associe l'utilisateur connecté 
            name=name,
            email=email,
            phone=phone,
            address=address,
            pickup_preference=pickup,
            clothing_types=clothing_types_str,
            condition=condition,
            quantity=quantity,
            description=description,
            photos=photos,
            service=service,
            consent=consent,
            prix_total=prix,
            code_unique=code_unique,
           
        )
        donation.save()
        messages.success(request, 'Votre don a été enregistré avec succès !')

        payload = {
            "apikey": "17680790006817e2ec364763.78554948",
            "site_id": "105894088",
            "transaction_id": "TXN123456789",  # Génère dynamiquement en pratique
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
            "return_url": "http://127.0.0.1:8000/payment/return",
            "channels": "ALL",
            "lang": "FR",
        }

        headers = {
            'Content-Type': 'application/json'
        }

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
                return redirect(result['data']['payment_url'])
                
            else:
                
                return JsonResponse({'error': result.get('message')})
        else:
            return JsonResponse({'error': 'Erreur de communication avec CinetPay'})


    return render(request, "formulaire/formulaire.html")


@login_required
def repassage(request):

    if request.method == 'POST':
        name = request.POST.get('nom')
        phone = request.POST.get('telephone')
        address = request.POST.get('adresse')
        collecte = request.POST.get('pickup')
        typeVetement = request.POST.get('typeVetement')
        quantite = request.POST.get('quantite')
        description = request.POST.get('description')
        service = request.POST.get('service')
        prix = request.POST.get('prix_total')
        code_unique = generer_code_unique('R')

        repassage = Repassage(
            utilisateur=request.user,
            name=name,
            # email=email,
            phone=phone,
            address=address,
            pickup_preference=collecte,
            type_Vetement=typeVetement,
            quantity=quantite,
            description=description,
            service=service,
            prix_total=prix,
            code_unique=code_unique,
        )
        repassage.save()
        messages.success(request, 'Votre don a été enregistré avec succès !')



        payload = {
            "apikey": "17680790006817e2ec364763.78554948",
            "site_id": "105894088",
            "transaction_id": "TXN123456789",  # Génère dynamiquement en pratique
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
            "return_url": "http://127.0.0.1:8000/payment/return",
            "channels": "ALL",
            "lang": "FR",
        }

        headers = {
            'Content-Type': 'application/json'
        }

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
                return redirect(result['data']['payment_url'])
                
            else:
                
                return JsonResponse({'error': result.get('message')})
        else:
            return JsonResponse({'error': 'Erreur de communication avec CinetPay'})


    return render(request, "formulaire/repassage.html")


@login_required
def blanchissage(request):

    if request.method == 'POST':
        name = request.POST.get('nom')
        phone = request.POST.get('telephone')
        address = request.POST.get('adresse')
        collecte = request.POST.get('pickup')
        typeVetement = request.POST.get('typeVetement')
        quantite = request.POST.get('quantite')
        description = request.POST.get('description')
        service = request.POST.get('service')
        prix = request.POST.get('prix_total')
        code_unique = generer_code_unique('B')

        blanchissage_1 = Blanchissage(
            utilisateur=request.user,
            name=name,
            phone=phone,
            address=address,
            pickup_preference=collecte,
            type_Vetement=typeVetement,
            quantity=quantite,
            description=description,
            service=service,
            prix_total=prix, 
            code_unique=code_unique, 
        )
        blanchissage_1.save()
        messages.success(request, 'Votre don a été enregistré avec succès !')



        payload = {
            "apikey": "17680790006817e2ec364763.78554948",
            "site_id": "105894088",
            "transaction_id": "TXN123456789",  # Génère dynamiquement en pratique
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
            "return_url": "http://127.0.0.1:8000/payment/return",
            "channels": "ALL",
            "lang": "FR",
        }

        headers = {
            'Content-Type': 'application/json'
        }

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
                return redirect(result['data']['payment_url'])
                
            else:
                
                return JsonResponse({'error': result.get('message')})
        else:
            return JsonResponse({'error': 'Erreur de communication avec CinetPay'})


    return render(request, "formulaire/blanchissage.html")



def suivie(request):
    return render(request, "formulaire/suivie.html")


@login_required
def historique(request):
        
    donation = Donation.objects.filter(utilisateur=request.user)
    repassage = Repassage.objects.filter(utilisateur=request.user)
    blanchissage = Blanchissage.objects.filter(utilisateur=request.user)

    context = {
        'donation' : donation,
        'repassage': repassage,
        'blanchissage': blanchissage,
    }

    return render(request, "formulaire/historique.html",context)


# @login_required
def messagerie(request):
    return render(request, "formulaire/messagerie.html")


# @login_required
def paiement(request):
    return render(request, "formulaire/paiement.html")





@login_required
def lessivage(request):

    if request.method == 'POST':
        for lessive in Donation.objects.all():
            statut_key = f"statut_{lessive.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and lessive.statut != nouveau_statut:
                lessive.statut = nouveau_statut
                lessive.save()
        return redirect('lessivage')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        lessive = Donation.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        lessive = Donation.objects.all()

    context = {
       'lessive' : lessive,
    }
    return render(request, "menu/lessivage.html", context)

# @login_required
def blanchi(request):

    if request.method == 'POST':
        for blanchire in Blanchissage.objects.all():
            statut_key = f"statut_{blanchire.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and blanchire.statut != nouveau_statut:
                blanchire.statut = nouveau_statut
                blanchire.save()
        return redirect('blanchi')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        blanchire = Blanchissage.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        blanchire = Blanchissage.objects.all()

    context = {
       'blanchire' : blanchire,
    }
    return render(request, "menu/blanchisage.html",context)

# @login_required
def repass(request):

    if request.method == 'POST':
        for repasse in Repassage.objects.all():
            statut_key = f"statut_{repasse.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and repasse.statut != nouveau_statut:
                repasse.statut = nouveau_statut
                repasse.save()
        return redirect('repass')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        repasse = Repassage.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        repasse = Repassage.objects.all()

    context = {
       'repasse' : repasse,
    }

    return render(request, "menu/repassage.html",context)



def generer_code_unique(prefixe, longueur=5):
    import string
    import random
    caracteres = string.ascii_uppercase + string.digits
    code = ''.join(random.choices(caracteres, k=longueur-1))
    return f"{prefixe}{code}"




def total_prix(request):
    total_donation = Donation.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_repassage = Repassage.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_blanchissage = Blanchissage.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_general = total_donation + total_repassage + total_blanchissage

    context = {
        'total_general': total_general,
        'lavage': Donation.objects.all(),
        'repass': Repassage.objects.all(),
        'blan': Blanchissage.objects.all(),
    }
    return render(request, 'dashboard/dashboard.html', context)


def client(request):

    client = UserProfile.objects.all()
    context = {
        'client': client,
    }
    return render(request, "menu/client.html",context)


def stock(request):
    return render(request, "menu/stock.html")


from django.http import JsonResponse, Http404
from .models import Donation, Repassage, Blanchissage
from django.contrib.auth.models import User

def detail_json(request, type, pk):
    if type == "lavage":
        obj = get_object_or_404(Donation, pk=pk)
    elif type == "repass":
        obj = get_object_or_404(Repassage, pk=pk)
    elif type == "blan":
        obj = get_object_or_404(Blanchissage, pk=pk)
    else:
        return JsonResponse({'error': 'Type inconnu'}, status=400)

    # Pour chaque champ, on vérifie s'il existe, sinon on met une valeur vide
    data = {
        'code_unique': getattr(obj, 'code_unique', ''),
        'name': getattr(obj, 'name', ''),
        'service': getattr(obj, 'service', ''),
        'date': str(getattr(obj, 'date', '')),
        'prix_total': float(getattr(obj, 'prix_total', 0)),
        'statut': getattr(obj, 'statut', ''),
        'phone': getattr(obj, 'phone', ''),
        'email': getattr(obj, 'email', ''),
        'address': getattr(obj, 'address', ''),
        'pickup_preference': getattr(obj, 'pickup_preference', ''),
        'type_Vetement': getattr(obj, 'clothing_types', ''),
        'quantity': getattr(obj, 'quantity', ''),
        'description': getattr(obj, 'description', ''),
        'utilisateur': str(getattr(obj, 'utilisateur', '')),
        'consent': getattr(obj, 'consent', ''),
        'clothing_types': getattr(obj, 'clothing_types', ''),
        'condition': getattr(obj, 'condition', ''),
    }
    return JsonResponse(data)



def imprime(request, type, pk):
    if type == "lavage":
        obj = get_object_or_404(Donation, pk=pk)
    elif type == "repass":
        obj = get_object_or_404(Repassage, pk=pk)
    elif type == "blan":
        obj = get_object_or_404(Blanchissage, pk=pk)
    else:
        obj = None
    return render(request, 'menu/imprime.html', {'commande': obj, 'type': type})


def imprime_client(request, type,pk):
    if type == "repass":
        obj = get_object_or_404(Repassage, pk=pk)
    elif type == "blanch":
        obj = get_object_or_404(Blanchissage, pk=pk)
    elif type == "donation":
        obj = get_object_or_404(Donation, pk=pk)
    else:
        obj = Noneimprime_client = Repassage.objects.get(pk=pk)
    context = {
        'imprime_client' : imprime_client,
    }

    return render(request, "formulaire/imprime.html",{'commande': obj, 'type': type})

