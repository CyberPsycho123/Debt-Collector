from django.shortcuts import render,redirect
from .models import debts
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

def home(request):
    if request.user.is_authenticated:
        dumbass=debts.objects.filter(user__icontains=request.user)
        debat={"debt":dumbass}
        return render(request,"debt/home.html",debat)
    else:
        return render(request,"debt/login.html")

def add(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            owes=request.POST.get("owes")
            amount=request.POST.get("amount")
            name=request.POST.get("name")
            reason=request.POST.get("reason")
            currency=request.POST.get("currency")
            currencies = {  "USD": "$","EUR": "€","GBP": "£","INR": "₹","JPY": "¥","CNY": "¥","RUB": "₽",
                      "KRW": "₩","AUD": "A$","CAD": "C$","NZD": "NZ$","SGD": "S$",       
                      "HKD": "HK$","CHF": "CHF","ZAR": "R","MXN": "$","BRL": "R$","SEK": "kr","NOK": "kr","DKK": "kr",       
                      "PLN": "zł","TRY": "₺","THB": "฿","IDR": "Rp","MYR": "RM","PHP": "₱","VND": "₫",
                      "AED": "د.إ","SAR": "﷼","KWD": "د.ك","BHD": "ب.د","EGP": "£","NGN": "₦",        
                      "ARS": "$","COP": "$","CLP": "$","UAH": "₴","CZK": "Kč","HUF": "Ft","RON": "lei",     
                      "ISK": "kr","TWD": "NT$","PKR": "₨","LKR": "Rs","BDT": "৳","NPR": "Rs","MAD": "د.م.",    
                      "JOD": "د.ا","QAR": "ر.ق","ILS": "₪","KES": "KSh","UGX": "USh","GHS": "₵"
                      }
            debt=debts(user=request.user,owes=owes,amount=amount,currency=currencies[currency],name=name,reason=reason,intial_amount=amount,remaining_amount="0")
            debt.save()
            return redirect("/welcome/")
        return render(request,"debt/add.html")
    else:
        return render(request,"debt/login.html")


def debt(request):
    if request.user.is_authenticated:
        debt=debts.objects.filter(user__icontains=request.user).filter(owes__icontains="owes me")
        debat={"debt":debt}
        return render(request,"debt/debt.html",debat)
    else:
        return render(request,"debt/login.html")
def debtto(request):
    if request.user.is_authenticated:
        debt=debts.objects.filter(user__icontains=request.user).filter(owes__icontains="I owe")
        debat={"debt":debt}
        return render(request,"debt/debtto.html",debat)
    else:
        return render(request,"debt/login.html")

def loged(request):
    if request.method=="POST":
        logeduser=request.POST.get("loganame")
        logedpass=request.POST.get("logapass")
        user=authenticate(username=logeduser,password=logedpass)
        if user is not None:
            login(request,user)
            return redirect("/")
    return render(request,"debt/login.html")

def register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("gmail")
        pass1=request.POST.get("pass1")
        pass2=request.POST.get("pass2")

        if pass1!=pass2:
            return redirect("/sign/")
    
        myuser=User.objects.create_user(email,email,pass1)
        myuser.first_name=username
        myuser.save()
    

    return render(request,"debt/register.html")

def logedout(request):
    logout(request)
    return render(request,"debt/login.html")

def debter(request,id):
    if request.user.is_authenticated:
        dumbass=debts.objects.filter(user__icontains=request.user)
        if id>len(dumbass) or id<=0:
            return redirect("/welcome/")
        dumb=dumbass[id-1]
        debat={"debt":dumb,"id":id}
        
        
        return render(request,"debt/insider.html",debat)
    else:
        return render(request,"debt/login.html")

def debter_owesme(request,id):
    if request.user.is_authenticated:
        debt=debts.objects.filter(user__icontains=request.user).filter(owes__icontains="owes me")
        if id>len(debt) or id<=0:
            return redirect("/welcome/")
        dumb=debt[id-1]
        debat={"debt":dumb}

        
        return render(request,"debt/insider2.html",debat)
    else:
        return render(request,"debt/login.html")

def debter_iowes(request,id):
    if request.user.is_authenticated:
        debt=debts.objects.filter(user__icontains=request.user).filter(owes__icontains="I owe")
        if id>len(debt) or id<=0:
            return redirect("/welcome/")
        dumb=debt[id-1]
        debat={"debt":dumb}        
        return render(request,"debt/insider3.html",debat)
    else:
        return render(request,"debt/login.html")

def welcome(request):
    return render(request,"debt/index.html")




@csrf_exempt  
def submit_payment(request):
    if request.method == "POST":
        
        data = json.loads(request.body)
        id=data.get("id")
        remaining = int(data.get("remaining"))
        payed = int(data.get("payed"))
        entry=int(data.get("entry"))
        full=data.get("full")
        username=data.get("username")
        debt = debts.objects.get(id=id,name=username)
        total_amount=remaining-entry
        debt.amount=total_amount
        if total_amount>=0:
            payment=payed+entry
            debt.remaining_amount=payment
        debt.save()

        if total_amount==0 or full=="on":
            debt.delete()
        
             
        return JsonResponse({"status": "ok","total_amount":total_amount,"payment":payment})
   