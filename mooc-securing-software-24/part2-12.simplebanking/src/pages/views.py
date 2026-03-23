from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Account
from django.db.models import Q
import json



@login_required
def addView(request):
	accUser = Account.objects.filter(owner__first_name=request.user)
	accUser.iban = request.POST.get('iban')
	accUser.save()
	print("accuser", accUser)
	return redirect('/')


@login_required
def homePageView(request):
	return render(request, 'pages/index.html')
