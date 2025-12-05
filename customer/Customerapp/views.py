from django.shortcuts import render
import string as s
import random as r

# Create your views here.

def first(request):
    return render(request, 'first.html')

def otp(request):
    v=s.digits
    li=list(v)
    res=r.sample(3,li)
    n=s.ascii_letters
    li1=list(n)
    res2=r.sample(3,li1)
    a="".join(res)
    b="".join(res2)
    c=a+b
    context={'ans':c}
    return  render(request,'otp.html',context)
    