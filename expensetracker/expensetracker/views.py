from django.shortcuts import render,redirect
from .services import TrackerServices

def homepage(request):
    return render(request,"index.html")

def registerform(request):
    return render(request,"userregistration.html")

def adduser(request):
    if request.method=="POST":
        uid=request.POST.get("userid")
        ps=request.POST.get("password")
        nm=request.POST.get("username")
        mob=request.POST.get("mobile")
        age=int(request.POST.get("age"))
        gen=request.POST.get("gender")
        occ=request.POST.get("occupation")
        ct=request.POST.get("city")
        obj=TrackerServices()
        msg=obj.addnewuser(uid ,ps ,nm, mob, age, gen, occ, ct)
    
    return render(request,"registerstatus.html",{'status':msg,'username':nm})

def userlogin(request):
    if request.method=="POST":
        uid=request.POST.get("userid")
        ps=request.POST.get("password")
        obj=TrackerServices()
        status= obj.checkuser(uid,ps)

        if status=='success':
            request.session['authenticated']=True
            request.session['user']=uid
            return redirect('/dashbord/')
        else:
            request.session['authenticated']=False
            return render(request,"loginfailed.html")     

def dashbord(request):
    if request.session.get('authenticated'):
        dname=request.session.get('user')

        return render(request,"userdashbord.html",{'usernm':dname})        
    else:
        return render(request,"index.html")

def change(request):
    return render(request,"changepassword.html")

def newexpense(request):
    return render(request,"NewExpense.html")

def addexpense(request):
    if request.method=='POST':
        uid=request.session.get("user")
        dt=request.POST.get("expense_date")
        cat=request.POST.get("category")   
        des=request.POST.get("description")
        amt=float(request.POST.get("amount"))
        mode=request.POST.get("paymentmode")
        obj=TrackerServices()
        msg= obj.addnewexpense(uid,dt,cat,des,amt,mode)

    return render(request,"ExpenseStatus.html",{'status':msg})

def showreport(request):
    uid=request.session.get("user")
    obj=TrackerServices()
    data=obj.generatereport(uid)

    return render(request,"Report.html",{'expdata':data})

def changepass(request):
    if request.method=="POST":
        uid=request.session.get('user')
        opass=request.POST.get("old_password")
        npass=request.POST.get("new_password")
        cpass=request.POST.get("confirm_password")
        obj=TrackerServices()
        status=obj.changeuserpassword(uid,opass,npass,cpass)

    return render(request,"ChangePassStatus.html",{'status':status})

def modify(request):
    return render(request,"ModifyExpense.html")

def modify_expense(request):
    if request.method=='POST':
        uid=request.session.get('user')
        exid=request.POST.get("expenseid") 
        dt=request.POST.get("expense_date") 
        cat=request.POST.get("category")   
        des=request.POST.get("description") 
        amt = request.POST.get("amount")
        amt = float(amt) if amt else None
        mode=request.POST.get("paymentmode")
        obj=TrackerServices()
        status= obj.modifyexpensedata(uid,exid,dt,cat,des,amt,mode)    

    return render(request,"modifystatus.html",{'status':status})

def delete(request):
    return render(request,"DeleteExpense.html")

def deletestatus(request):
    if request.method=='POST':
        uid=request.session.get('user')
        exid=request.POST.get("expenseid")
        obj=TrackerServices()
        status=obj.deleteexpensestatus(uid,exid)
    return render(request,"DeleteStatus.html",{'status':status})  

def search(request):
    return render(request,"SearchExpense.html")

def search_by_date(request):
    if request.method=='POST':
        uid=request.session.get('user')
        sdt=request.POST.get('start_date')
        edt=request.POST.get('end_date')
        obj=TrackerServices()
        data=obj.search_expense_date(uid,sdt,edt)
    return render(request,"SearchReport.html",{'report':data})





