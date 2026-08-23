from django.shortcuts import render
from app.models import Employee
# Create your views here.

def createemp_home(request):
    response=render(request,"empcreate_temp.html")
    return response

def home(request):
    response=render(request,"base.html")
    return response

def createemp(request):
    empno=int(request.POST.get('empno'))
    ename=request.POST.get('ename')
    salary=float(request.POST.get("salary"))
    job=request.POST.get('job')
    qs=Employee.objects.create(empno=empno,ename=ename,job=job,salary=salary)
    response=render(request,'base.html',context={'msg':"Employee Created"})
    return response

def listemployees(request):
    qs=Employee.objects.all()
    response=render(request,"listemp_temp.html",context={"qs":qs})
    return response

def editempview(request,empno): #Here used path parameter
    emp=Employee.objects.get(empno=empno)
    response=render(request,"editemp_temp.html",context={"emp":emp})
    return response

def updateempview(request):
    empno=request.POST.get("empno")
    ename=request.POST.get("ename")
    job=request.POST.get("job")
    salary=request.POST.get("salary")
    emp=Employee.objects.get(empno=empno)
    emp.ename=ename
    emp.job=job
    emp.salary=salary
    emp.save()
    response=render(request,"base.html",context={'msg':"Employee Updated"})
    return response

def deleteempview(request,empno):
    emp=Employee.objects.get(empno=empno)
    emp.delete()
    response=render(request,"base.html",context={'msg':'Employee deleted'})
    return response

