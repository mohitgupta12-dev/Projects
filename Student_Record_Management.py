def success():
    while True:
        print("-------------------------------------------------------------------")
        print("************************MAIN MENU**********************************")
        print("-------------------------------------------------------------------")
        print("1.Add Record")
        print("2.Display Record")
        print("3.Search Record")
        print("4.Delete Record")
        print("5.Update Record")
        print("6.Exit")
        print("-------------------------------------------------------------------")


#Add Record
        
        a=int(input("Enter Your Choice:-"))
        if(a==1):
            print("---------------------------------------------------------------")
            print("****************Enter Details Of Students**********************")
            print("---------------------------------------------------------------")
            R=input("Enter Roll no:")
            N=input("enter Name:")
            F=input("Enter Class:")
            D=input("Enter Fees:")
            mycursor=mydatabase.cursor()
            sql="insert into students (Roll_no,Name,Class,Fee)values(%s,%s,%s,%s)"
            valu=(R,N,F,D)
            mycursor.execute(sql,valu)
            mydatabase.commit()
            print("\t\tInformation Saved")
            print("---------------------------------------------------------------")

#Display all information
            
        elif(a==2):
            mycursor=mydatabase.cursor()
            mycursor.execute("select * from students")
            myresult=mycursor.fetchall()
            t=PrettyTable(['Roll_no','Name','Class','Fees'])
            for Roll_no,Name,cls,fee in myresult:
                t.add_row([Roll_no,Name,cls,fee])
            print(t)


#search student by roll_no

        elif(a==3):
            print("---------------------------------------------------------------")
            print("*****************Search Student By RollNo**********************")
            print("---------------------------------------------------------------")
            r_1=input("Enter Student Rollno:")
            mycursor=mydatabase.cursor()
            mycursor.execute("select * from students where roll_no="+r_1)
            myresult=mycursor.fetchall()
            t=PrettyTable(['Roll_no','Name','Class','Fees'])
            for Roll_no,Name,cls,fee in myresult:
                t.add_row([Roll_no,Name,cls,fee])
            print(t)
                
#delete student information by rollno
            
        elif(a==4):
            print("---------------------------------------------------------------")
            print("*****************Delete record By RollNo***********************")
            print("---------------------------------------------------------------")
            r_1=input("enter student rollno whose information you want to delete:")
            mycursor=mydatabase.cursor()
            mycursor.execute("delete from students where roll_no="+r_1)
            mydatabase.commit()
            print("\t\tRecord Deleted Successfully!!!")
            print("---------------------------------------------------------------")
                
#delete student fee by rollno
            
        elif(a==5):
            r_1=input("enter student whose fees you want to update")
            Newfees=input("New Fees:")
            mycursor=mydatabase.cursor()
            mycursor.execute("Update Students set Fee="+Newfees+' where Roll_no='+r_1+';')
            mydatabase.commit()
            mycursor.execute("select * from students where Roll_no="+str(r_1))
            myresult=mycursor.fetchall()
            t=PrettyTable(['Roll_no','Name','Class','Fee'])
            for Roll_no,Name,cls,fee in myresult:
                t.add_row([Roll_no,Name,cls,fee])
            print(t)

        else:
            exit()
            



                    
#main program
                    
from prettytable import PrettyTable
import mysql.connector

mydatabase=mysql.connector.connect(host="localhost",user="root",passwd="root")

# creating database & table

mycursor=mydatabase.cursor()

mycursor.execute("create database if not exists student_record")
mycursor.execute("use student_record")
mycursor.execute("create table if not exists students(roll_no integer,name varchar(30),class varchar(5),fee integer)")

while True:
    print("-----------------------------------------------------------------------")
    print("**********************************LOGIN********************************")
    print("-----------------------------------------------------------------------")
    username=input("enter username:")
    password=input("enter password:")
    if username=="computer" and password=="root":
        print("\t\t\t\tLogin Successfully")
        success()
    else:
        print("-------------------------------------------------------------------")
        print("\t\t\tInvalid Username or Password!!!")
        print("-------------------------------------------------------------------")
        break
