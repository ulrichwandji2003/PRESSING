from random import random
from django.shortcuts import *
import requests
from AUTH.models import UserProfile
from django.contrib.auth.models import User
from .models import Donation, Repassage, Blanchissage
from django.contrib import messages
from .models import Message
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from cinetpay_sdk.s_d_k import Cinetpay
import json
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def dashboard(request):
    dashboard = UserProfile.objects.all()
    repass = Repassage.objects.all()
    blan = Blanchissage.objects.all()
    lavage = Donation.objects.all()
    context = {
       'dashboard' : dashboard,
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


    return render(request, "formulaire/blanchissage.html")



def suivie(request):
    return render(request, "formulaire/suivie.html")


@login_required
def historique(request):
        
    donations = Donation.objects.filter(utilisateur=request.user)
    repassage = Repassage.objects.filter(utilisateur=request.user)
    blanchissages = Blanchissage.objects.filter(utilisateur=request.user)

    # Préparer le contexte pour le template
    context = {
        'donations': donations,
        'repassage': repassage,
        'blanchissages': blanchissages,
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
        for repasse in Donation.objects.all():
            statut_key = f"statut_{repasse.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and repasse.statut != nouveau_statut:
                repasse.statut = nouveau_statut
                repasse.save()
        return redirect('lessivage')
    
    lessive = Donation.objects.all()
    context = {
       'lessive' : lessive,
    }
    return render(request, "menu/lessivage.html", context)

# @login_required
def blanchi(request):

    if request.method == 'POST':
        for repasse in Blanchissage.objects.all():
            statut_key = f"statut_{repasse.id}"
            nouveau_statut = request.POST.get(statut_key)
            if nouveau_statut and repasse.statut != nouveau_statut:
                repasse.statut = nouveau_statut
                repasse.save()
        return redirect('blanchi')
    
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
    
    repasse = Repassage.objects.all()
    context = {
       'repasse' : repasse,
    }

    return render(request, "menu/repassage.html",context)



@login_required
def envoyer_message(request):
    if request.method == 'POST':
        print("Requête POST reçue")

        texte = request.POST.get('texte')
        receiver_id = request.POST.get('receiver_id')
        fichier = request.FILES.get('fichier')
        print(texte)
        
        receiver = User.objects.get(id=receiver_id)
        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            texte=texte,
            fichier=fichier
        )
        return redirect('repass')  # remplace par le nom de ta vue actuelle

    return render(request, "menu/repassage.html")



def generer_code_unique(prefixe, longueur=5):
    import string
    import random
    caracteres = string.ascii_uppercase + string.digits
    code = ''.join(random.choices(caracteres, k=longueur-1))
    return f"{prefixe}{code}"
