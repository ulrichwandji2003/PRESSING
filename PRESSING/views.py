
from django.shortcuts import *
import requests
from AUTH.models import Client
from django.contrib.auth.models import User
from .models import Service, Vetement, Traitement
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

    dashboard = Client.objects.all()
    service = Service.objects.all()
    blan = Traitement.objects.all()
    lavage = Vetement.objects.all()


    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        service = Service.objects.filter(
            Q(name__icontains=recherche_term) | 
            Q(code_unique__icontains=recherche_term)
        )
        # repass = Repassage.objects.filter(
        #     Q(name__icontains=recherche_term) | 
        #     Q(code_unique__icontains=recherche_term)
        # )
        # blan = Blanchissage.objects.filter(
        #     Q(name__icontains=recherche_term) |
        #     Q(code_unique__icontains=recherche_term)
        # )
    else:
        vetement = Vetement.objects.all()
        taritement = Traitement.objects.all()
        service = Service.objects.all()

    total_service = Service.objects.aggregate(total=Sum('prix'))['total']
    total_general = total_service
    
    nb_clients = User.objects.count() - 1
    nb_services = Service.objects.count()

    Service_waiting = Service.objects.filter(statut="En File d Attente").count()
    total_waiting = Service_waiting 


    context = {
        'total_waiting': total_waiting,
        'nb_clients': nb_clients,
        'total_general': total_general,
        # 'dashboard' : dashboard,
        'nb_services' : nb_services,
        'service' : service,
        'blan' : blan,
        'lavage' : lavage,  
    }
    return render(request, "dashboard/dashboard.html",context)


@login_required
def dashboard_client(request):
    if request.user.is_authenticated:
        pro = Service.objects.filter(utilisateur=request.user)
        context = {
            'pro': pro,
        }
        return render(request, "dashboard/dashboard_client.html", context)
    else:
        return redirect('login')  # Redirige vers la page de connexion si non authentifié


@login_required
def formulaire(request):

    if request.method == 'POST':
        type_service = request.POST.get("type_service")
        pickup = request.POST.get("pickup")
        clothing_types = request.POST.getlist("clothingType")
        condition = request.POST.get("condition")
        quantity = request.POST.get("quantity")
        description = request.POST.get("description")
        prix_total = request.POST.get("prix_total")
        couleur = request.POST.get("couleur")
        photos = request.FILES.getlist("photos")
        code_unique = generer_code_unique('L')  # Génère le code
         

        service = Service( 
            utilisateur = request.user,
            genre=pickup,
            type_service=type_service,
            quantite=quantity,
            description=description,
            prix=prix_total,
            code_unique=code_unique,
            couleurs=couleur,
           
        )

        vetement = Vetement(
            type_vetement=", ".join(clothing_types),
            libelle=condition,

        )

        traitement = Traitement(
            service=service,
            vetement=vetement,
            image=photos[0] if photos else None,
            couleur=couleur,
            description=description,
            quantite=quantity,
            prix_estimatif=prix_total,
        )

        service.save()
        vetement.save()
        traitement.save()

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
        type_service = request.POST.get("type_service")
        pickup = request.POST.get("pickup")
        clothing_types = request.POST.getlist("clothingType")
        condition = request.POST.get("condition")
        quantity = request.POST.get("quantity")
        description = request.POST.get("description")
        prix_total = request.POST.get("prix_total")
        couleur = request.POST.get("couleur")
        photos = request.FILES.getlist("photos")
        code_unique = generer_code_unique('R')  # Génère le code
         

        service = Service( 
            utilisateur = request.user,
            genre=pickup,
            type_service=type_service,
            quantite=quantity,
            description=description,
            prix=prix_total,
            code_unique=code_unique,
            couleurs=couleur,
           
        )

        vetement = Vetement(
            type_vetement=", ".join(clothing_types),
            libelle=condition,

        )

        traitement = Traitement(
            service=service,
            vetement=vetement,
            image=photos[0] if photos else None,
            couleur=couleur,
            description=description,
            quantite=quantity,
            prix_estimatif=prix_total,
        )

        service.save()
        vetement.save()
        traitement.save()
        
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
        type_service = request.POST.get("type_service")
        pickup = request.POST.get("pickup")
        clothing_types = request.POST.getlist("clothingType")
        condition = request.POST.get("condition")
        quantity = request.POST.get("quantity")
        description = request.POST.get("description")
        prix_total = request.POST.get("prix_total")
        couleur = request.POST.get("couleur")
        photos = request.FILES.getlist("photos")
        code_unique = generer_code_unique('B')  # Génère le code
         

        service = Service( 
            genre=pickup,
            type_service=type_service,
            quantite=quantity,
            description=description,
            prix=prix_total,
            code_unique=code_unique,
            couleurs=couleur,
           
        )

        vetement = Vetement(
            type_vetement=", ".join(clothing_types),
            libelle=condition,

        )

        traitement = Traitement(
            service=service,
            vetement=vetement,
            image=photos[0] if photos else None,
            couleur=couleur,
            description=description,
            quantite=quantity,
            prix_estimatif=prix_total,
        )

        service.save()
        vetement.save()
        traitement.save()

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
        
    service = Service.objects.filter(utilisateur=request.user)

    context = {
        'service' : service,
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

    # SERVICE_TYPES = ['lavage', 'nettoyage_sec']

    if request.method == 'POST':
        for lessive in Service.objects.all():
            statut_key = f"statut_{lessive.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and lessive.statut != nouveau_statut:
                lessive.statut = nouveau_statut
                lessive.save()
        return redirect('lessivage')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        lessive = Service.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        lessive = Service.objects.filter(Q(type_service='Nettoyage à Sec') | Q(type_service='jean'))


    context = {
       'lessive' : lessive,
    }
    return render(request, "menu/lessivage.html", context)


@login_required
def repass(request):

    if request.method == 'POST':
        for repass in Service.objects.all():
            statut_key = f"statut_{repass.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and repass.statut != nouveau_statut:
                repass.statut = nouveau_statut
                repass.save()
        return redirect('repass')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        repassage = Service.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        repassage = Service.objects.filter(type_service='repassage')

    context = {
       'repassage' : repassage,
    }
    return render(request, "menu/repassage.html", context)


@login_required
def blanchir(request):
    if request.method == 'POST':
        for blanch in Service.objects.all():
            statut_key = f"statut_{blanch.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and blanch.statut != nouveau_statut:
                blanch.statut = nouveau_statut
                blanch.save()
        return redirect('blanchir')
    
    if 'recherche' in request.GET:
        recherche_term = request.GET['recherche']
        blanchire = Service.objects.filter(
            Q(name__icontains=recherche_term) |
            Q(code_unique__icontains=recherche_term)
        )
    else:
        blanchire = Service.objects.filter(type_service='blanchissage')

    context = {
       'blanchire' : blanchire,
    }
    return render(request, "menu/blanchisage.html", context)


def generer_code_unique(prefixe, longueur=5):
    import string
    import random
    caracteres = string.ascii_uppercase + string.digits
    code = ''.join(random.choices(caracteres, k=longueur-1))
    return f"{prefixe}{code}"




def total_prix(request):
    total_service = Service.objects.aggregate(total=Sum('prix_total'))['total'] or 0
    total_general = total_service 

    context = {
        'total_general': total_general,
        'lavage': Service.objects.all(),
    }
    return render(request, 'dashboard/dashboard.html', context)


def client(request):

    client = Client.objects.all()
    context = {
        'client': client,
    }
    return render(request, "menu/client.html",context)


def stock(request):
    return render(request, "menu/stock.html")


from django.http import JsonResponse, Http404
from .models import Service
from django.contrib.auth.models import User

def detail_json(request, type, pk):
    if type == "lavage":
        obj = get_object_or_404(Service, pk=pk)
    else:
        return JsonResponse({'error': 'Type inconnu'}, status=400)

    # Pour chaque champ, on vérifie s'il existe, sinon on met une valeur vide
    data = {
        'code_unique': getattr(obj, 'code_unique', ''),
        'name': getattr(obj, 'name', ''),
        'type_service': getattr(obj, 'type_service', ''),
        'date_creation': str(getattr(obj, 'date_creation', '')),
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
        obj = get_object_or_404(Service, pk=pk)
    elif type == "repass":
        obj = get_object_or_404(Repassage, pk=pk)
    elif type == "blan":
        obj = get_object_or_404(Blanchissage, pk=pk)
    else:
        obj = None
    return render(request, 'menu/imprime.html', {'commande': obj, 'type': type})


def imprime_client(request, type,pk):
    if type == "service":
        obj = get_object_or_404(Service, pk=pk)

    else:
        obj = Noneimprime_client = Service.objects.get(pk=pk)
    context = {
        'imprime_client' : imprime_client,
    }

    return render(request, "formulaire/imprime.html",{'commande': obj, 'type': type})

