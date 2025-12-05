from django.shortcuts import render
import random as r
import string as s

# Create your views here.

def otp(request):
    a=s.digits
    res=list(a)
    b=r.sample(res,6)
    result="".join(b)
    context={'ans':result}
    return render(request,'otp.html',context)
    
