from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from .models import Account, Post
from cryptography.fernet import Fernet
from pathlib import Path
from django.conf import settings

def encryptcontent(content):
    keypath = Path(settings.BASE_DIR) / "encryption.key"
    with open(keypath, "rb") as file:
        key = file.read()

    return Fernet(key).encrypt(content.encode()).decode()

def decryptcontent(content):
    keypath = Path(settings.BASE_DIR) / "encryption.key"
    with open(keypath, "rb") as file:
        key = file.read()

    return Fernet(key).decrypt(content.encode()).decode()

# Create your views here.

def homePageView(request):
    if request.user.is_authenticated:
        mynotes = Post.objects.filter(owner=request.user)
        notesforsale = Post.objects.filter(forsale=True).exclude(owner=request.user)
        account = Account.objects.get(user=request.user)
        return render(request, "index.html", {"mynotes": mynotes, "notesforsale": notesforsale, "account": account})

    return render(request, "index.html")

def registerView(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password == password2:
            user = User.objects.create_user(username=username, password=password)
            Account.objects.create(user=user, balance=100)
            return redirect("/")

    return render(request, "register.html")

def loginView(request):
    failed = request.session.get("failedlogins", 0)

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        #FLAW 5 FIX: UNCOMMENT LINES 58-68, REMOVE LINES 70-74
        #if failed < 5:
        #    user = authenticate(request, username=username, password=password)

        #    if user is not None:
        #        login(request, user)
        #        return redirect("/")
        #    else: request.session["failedlogins"] = failed + 1
        #    print("Failed login attempts:", request.session.get("failedlogins", 0))
        
        #else:
        #    return render(request, "login.html", {"error": "Too many failed attempts to log in."})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/")
        
    return render(request, "login.html")
        
    
            

def logoutView(request):
    if request.method == "POST":
        logout(request)
    return redirect("/")



def createNoteView(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        #FLAW 2 FIX: UNCOMMENT LINES 94, 114, 127 AND 140
        #content = encryptcontent(content)
        forsale = request.POST.get("forsale") == "on"

        if forsale: price = int(request.POST.get("price"))
        else: price = 0

        Post.objects.create(owner=request.user, title=title, content=content, forsale=forsale, price=price)
        return redirect("/")

    return render(request, "create.html")

def noteView(request, post_id):
    post = Post.objects.get(id=post_id)
    content = post.content

    #FLAW 1 FIX: UNCOMMENT LINES 110-111
    #if post.forsale != True and request.user != post.owner:
    #    return redirect("/")
    
    #FLAW 2 FIX: UNCOMMENT LINES 94, 114, 127 AND 140
    #content = decryptcontent(content)
    
    return render(request, "note.html", {"post": post, "content": content})


def editNoteView(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.method == "POST":
        post.title = request.POST.get("title")
        post.content = request.POST.get("content")

        #FLAW 2 FIX: UNCOMMENT LINES 94, 114, 127 AND 140
        #post.content = encryptcontent(post.content)

        post.forsale = request.POST.get("forsale") == "on"

        if post.forsale: post.price = int(request.POST.get("price"))
        else: post.price = 0

        post.save()
        return redirect(f"/note/{post.id}")
    
    content = post.content

    #FLAW 2 FIX: UNCOMMENT LINES 94, 114, 127 AND 140
    #content = decryptcontent(content)

    return render(request, "edit.html", {"post": post, "content": content})
    
def deleteNoteView(request, post_id):
    post = Post.objects.get(id=post_id)
    post.delete()
    return redirect("/")



def profileView(request, user_id):
    user = User.objects.get(id=user_id)
    notesforsale = Post.objects.filter(forsale=True, owner=user)

    return render(request, "profile.html", {"profileuser": user, "notesforsale": notesforsale})

def searchView(request):
    query = request.GET.get("query")
    #FLAW 3 FIX: UNCOMMENT LINES 160-164, REMOVE LINES 166-169
    #results = []
    
    #if query:
    #    results = Post.objects.filter(title__icontains=query, forsale=True)
    #else: query = ""

    if query:
        sql = ("SELECT id, title FROM webapplication_post WHERE forsale = 1 AND title LIKE '%%" + query + "%%'")
    else: sql = ("SELECT id, title FROM webapplication_post WHERE forsale = 1 AND title LIKE ' '")
    results = Post.objects.raw(sql)

    return render(request, "search.html", {"results": results, "query": query})


@login_required
def buyNoteView(request, post_id):
    post = Post.objects.get(id=post_id)
    buyer = Account.objects.get(user=request.user)
    seller = Account.objects.get(user=post.owner)

    if post.forsale and post.owner != request.user:
        if request.method == "POST":
            if buyer.balance >= post.price:
                buyer.balance -= post.price
                seller.balance += post.price
                post.owner = request.user
                post.forsale = False
                buyer.save()
                seller.save()
                post.save()
            
    return redirect(f"/note/{post.id}")

@login_required
def transferView(request):
    accounts = Account.objects.exclude(user_id=request.user.id)

    if request.method == "POST":
        fromuser = Account.objects.get(user=request.user)
        touser = Account.objects.get(user=User.objects.get(username=request.POST.get("touser")))
        amount = int(request.POST.get("amount"))
        if fromuser.balance >= amount and amount > 0 and fromuser != touser:
            fromuser.balance -= amount
            touser.balance += amount
            fromuser.save()
            touser.save()
        
        return redirect("/")
    
    return render(request, "transfer.html", {"accounts": accounts})


    





