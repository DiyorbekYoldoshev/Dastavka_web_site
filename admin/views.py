from django.shortcuts import render
from user.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required


