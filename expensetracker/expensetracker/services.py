import pymysql

class TrackerServices:
    def addnewuser(self,uid,ps,nm,mob,age,gen,occ,ct):
        try:
            con=pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            curs.execute(f"insert into users values('{uid}','{ps}','{nm}','{mob}','{age}','{gen}','{occ}','{ct}')")
            con.commit()
            msg='success'
            con.close()
        except:
            msg='failed'
        
        return msg    

    def checkuser(self,uid,ps):
        try:
            con= pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            curs.execute(f"select * from users where userid='{uid}'and password='{ps}'")
            data =curs.fetchone()
            if data:
                msg='success' 
            else:
                msg='failed'
            con.close()
        except:
            msg='failed'
        
        return msg 

    def addnewexpense(self,uid,dt,cat,des,amt,mode):
        try:
            con=pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            curs.execute(f"insert into expenses(userid,expense_date,category,description,amount,paymentmode) values('{uid}','{dt}','{cat}','{des}',{amt},'{mode}')")
            con.commit()
            msg='Expense Entry Recorded Successfuly'
            con.close()
        except:
            msg='Expense Is Failed'
            
        return msg    

    def generatereport(self,uid):
        con= pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
        curs=con.cursor()
        curs.execute(f"select * from expenses where userid='{uid}'")
        data=curs.fetchall()
        con.close()
        return data

    def changeuserpassword(self,uid,opass,npass,cpass):
        if npass==cpass:
            con=pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            cnt=curs.execute(f"update users set password='{npass}' where userid='{uid}' and password='{opass}'")
            con.commit()
            if cnt>0:
                status="Password changed successful"
            else:
                status="current password incorect"
            con.close()
        else:
            status="New passwords mismatched"  
        return status          

    def modifyexpensedata(self,uid,exid,dt,cat,des,amt,mode):
        try:
            con=pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            curs.execute(f"update expenses set expense_date='{dt}',category='{cat}',description='{des}',amount={amt},paymentmode='{mode}' where expenseid='{exid}' and userid='{uid}'")
            con.commit()
            status='Expense Modify Successfuly'
            con.close()
        except:
            status='Expense Modify Failed'
        return status  

    def deleteexpensestatus(self,uid,exid):
        try:
            con=pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
            curs=con.cursor()
            curs.execute(f"delete from expenses where expenseid='{exid}' and userid='{uid}'")
            con.commit()
            status="You Expense Deleted Successfuly"
        except:
            status="You Expense ID Wrong, SO Deleted Failed  " 
        return status   

    def search_expense_date(self,uid,sdt,edt):
       
        con= pymysql.connect(host='mysql-pyprojects-python-apps123.b.aivencloud.com',user='Kartikesh',port=17803 ,password='AVNS_0ZdDEPnG0b3fFgXt8-A',database='munnadb')
        curs=con.cursor()
        curs.execute(f"select * from expenses where userid='{uid}'and expense_date BETWEEN '{sdt}' and '{edt}'")
        data=curs.fetchall()
        con.close()
        return data
