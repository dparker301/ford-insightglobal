#!/usr/bin/python

import tkinter
import sys
import os
import shutil
import datetime
import time
import cx_Oracle
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import tkinter as tk
from datetime import datetime



#Sourcing Oracle Database Binaries
try:
	if sys.platform.startswith("darwin"):
		lib_dir = os.path.join(os.environ.get("HOME"), "Downloads",
								"instantclient_19_8")
		cx_Oracle.init_oracle_client(lib_dir=lib_dir)
	elif sys.platform.startswith("win32"):
		lib_dir= C:\Users\*\Downloads\instantclient-basic-windows.x64-19.11.0.0.0dbru\instantclient_19_11"
		cx_Oracle.init_oracle_client(lib_dir=lib_dir)
	else:
		lib_dir=r"/u01/app/oracle/product/12.1.0.2/db_2/lib"
		cx_Oracle.init_oracle_client(lib_dir=lib_dir)
except Exception as err:
	print("Whoops!")
	print(err);
	sys.exit(1);

#Creating a GUI
root=tkinter.Tk()
root.title("User Profile Creation")

#Creating Tabs for Input and View 
tabControl=ttk.Notebook(root)
Input_tab=ttk.Frame(tabControl)
tabControl.add(Input_tab, text = "User Profile Creation")
View_tab=ttk.Frame(tabControl)
tabControl.add(View_tab, text = "View Customer Infortmation")
tabControl.pack(fill='both', expand=TRUE)


#Create a new frame 
frm_form=ttk.Frame(Input_tab)
frm_form.pack()
#Create label and text boxes for Firstname
lbl_fname=tkinter.Label(master=frm_form, text="First Name")
txt_fname=tkinter.Entry(master=frm_form, width=30)
lbl_fname.grid(row=0, column=0, sticky="e")
txt_fname.grid(row=0, column=1)

#Creating the label and text box for Last Name
lbl_mname=tkinter.Label(master=frm_form, text="Middle Initial")
txt_mname=tkinter.Entry(master=frm_form, width=3)
lbl_mname.grid(row=1, column=0, sticky="e")
txt_mname.grid(row=1, column=1)

#Creating the label and text box for Last Name
lbl_lname=tkinter.Label(master=frm_form, text="Last Name")
txt_lname=tkinter.Entry(master=frm_form, width=30)
lbl_lname.grid(row=2, column=0, sticky="e")
txt_lname.grid(row=2, column=1)

#Creating the label and text box for Gender
lbl_gender=tkinter.Label(master=frm_form, text="Gender")
txt_gender_frame=tkinter.Entry(master=frm_form, width=15)
lbl_gender.grid(row=3, column=0, sticky="e")
txt_gender_frame.grid(row=3, column=1)

txt_gender=StringVar()
txt_gender_yes=ttk.Radiobutton(txt_gender_frame, text = 'Male', variable=txt_gender, value='M')
txt_gender_yes.pack(side=LEFT)
txt_gender_no=ttk.Radiobutton(txt_gender_frame, text = 'Female', variable=txt_gender, value='F')
txt_gender_no.pack(side=LEFT)

#Creating the label and text box for Date of Birth
lbl_dob=tkinter.Label(master=frm_form, text="Date of Birth")
txt_dob=tkinter.Entry(master=frm_form, width=30)
lbl_dob.grid(row=4, column=0, sticky="e")
txt_dob.grid(row=4, column=1)

year_dob=ttk.Combobox(txt_dob,values=[i for i in range(1970,2005)],state = "readonly",width=5 )
year_dob.pack(side=LEFT)
year_dob.set('Year')
month_dob=ttk.Combobox(txt_dob,values=[i for i in range(1,13)],state = "readonly" ,width=5)
month_dob.pack(side=LEFT)
month_dob.set('Month')
day_dob=ttk.Combobox(txt_dob,values=[i for i in range(1,32)],state = "readonly",width=5 )
day_dob.pack(side=LEFT)
day_dob.set('Day')

#Creating the label and text box for Email
lbl_email=tkinter.Label(master=frm_form, text="E-mail Address")
txt_email=tkinter.Entry(master=frm_form, width=30)
lbl_email.grid(row=5, column=0, sticky="e")
txt_email.grid(row=5, column=1)


#Creating the label and text box for Credit Card Number
lbl_ccno=tkinter.Label(master=frm_form, text="Credit Card Number")
txt_ccno=tkinter.Entry(master=frm_form, width=30)
lbl_ccno.grid(row=6, column=0, sticky="e")
txt_ccno.grid(row=6, column=1)

#Creating the label and text box for expiration date
lbl_cc_exp=tkinter.Label(master=frm_form, text="Credit Card Expiration Date")
txt_cc_exp=tkinter.Entry(master=frm_form, width=30)
lbl_cc_exp.grid(row=7, column=0, sticky="e")
txt_cc_exp.grid(row=7, column=1)

year_cc_ecp=ttk.Combobox(txt_cc_exp,values=[i for i in range(2022,2050)],state = "readonly",width=5 )
year_cc_ecp.pack(side=LEFT)
year_cc_ecp.set('Year')
month_cc_ecp=ttk.Combobox(txt_cc_exp,values=[i for i in range(1,13)],state = "readonly" ,width=5)
month_cc_ecp.pack(side=LEFT)
month_cc_ecp.set('Month')
day_cc_ecp=ttk.Combobox(txt_cc_exp,values=[i for i in range(1,32)],state = "readonly",width=5 )
day_cc_ecp.pack(side=LEFT)
day_cc_ecp.set('Day')


#Creating the label and text box for CC_type
lbl_cc_type=tkinter.Label(master=frm_form, text="Credit Card Type")
txt_cc_type=ttk.Combobox(master=frm_form, width=10,values=['VISA','MASTER CARD','AMERICAN EXPRESS','DISCOVER'],state='readonly')
lbl_cc_type.grid(row=8, column=0, sticky="e")
txt_cc_type.grid(row=8, column=1)

#Creating the label and text box for CVV
lbl_cvv=tkinter.Label(master=frm_form, text="CVV Code")
txt_cvv=tkinter.Entry(master=frm_form, width=5)
lbl_cvv.grid(row=9, column=0, sticky="e")
txt_cvv.grid(row=9, column=1)

#Creating the label and text box for Default Card
lbl_default_card=tkinter.Label(master=frm_form, text="Is this your default credit card? Yes/No")
txt_default_card_frame=tkinter.Entry(master=frm_form, width=10)
lbl_default_card.grid(row=10, column=0, sticky="e")
txt_default_card_frame.grid(row=10, column=1)

txt_default_card = StringVar()
txt_default_card_yes = ttk.Radiobutton(txt_default_card_frame, text = 'Yes', variable=txt_default_card, value='Y')
txt_default_card_yes.pack(side=LEFT)
txt_default_card_no = ttk.Radiobutton(txt_default_card_frame, text = 'No', variable=txt_default_card, value='N')
txt_default_card_no.pack(side=LEFT)

#Creating the label and text box for Street Address
lbl_street_address=tkinter.Label(master=frm_form, text="Street Address")
txt_street_address=tkinter.Entry(master=frm_form, width=30)
lbl_street_address.grid(row=11, column=0, sticky="e")
txt_street_address.grid(row=11, column=1)

#Creating the label and text box for City
lbl_city=tkinter.Label(master=frm_form, text="City")
txt_city=tkinter.Entry(master=frm_form, width=30)
lbl_city.grid(row=12, column=0, sticky="e")
txt_city.grid(row=12, column=1)

#Creating the label and tex box for State
lbl_State=tkinter.Label(master=frm_form, text="State")
txt_State=tkinter.Entry(master=frm_form, width=3)
lbl_State.grid(row=13, column=0, sticky="e")
txt_State.grid(row=13, column=1)

#Creating the label and tex box for Shipping Address
lbl_Shipping_address=tkinter.Label(master=frm_form, text="Shipping Address (Y/N)")
txt_Shipping_address_frame=tkinter.Entry(master=frm_form, width=3)
lbl_Shipping_address.grid(row=14, column=0, sticky="e")
txt_Shipping_address_frame.grid(row=14, column=1)

txt_shipping = StringVar()
txt_shipping_yes = ttk.Radiobutton(txt_Shipping_address_frame, text = 'Yes', variable=txt_shipping, value='Y')
txt_shipping_yes.pack(side=LEFT)
txt_shipping_no = ttk.Radiobutton(txt_Shipping_address_frame, text = 'No', variable=txt_shipping, value='N')
txt_shipping_no.pack(side=LEFT)

#Creating the label and tex box for Billing Address
lbl_billing_address=tkinter.Label(master=frm_form, text="Billing Address (Y/N)")
txt_billing_address_frame=tkinter.Entry(master=frm_form, width=3)
lbl_billing_address.grid(row=15, column=0, sticky="e")
txt_billing_address_frame.grid(row=15, column=1)

#Radio buttons for billing y/n
txt_billing = StringVar()
txt_billing_yes = ttk.Radiobutton(txt_billing_address_frame, text = 'Yes', variable=txt_billing, value='Y')
txt_billing_yes.pack(side=LEFT)
txt_billing_no = ttk.Radiobutton(txt_billing_address_frame, text = 'No', variable=txt_billing, value='N')
txt_billing_no.pack(side=LEFT)

#Creating the label and tex box for Default Address
lbl_default_address=tkinter.Label(master=frm_form, text="Default Address (Y/N)")
txt_default_address_frame=tkinter.Entry(master=frm_form, width=3)
lbl_default_address.grid(row=16, column=0, sticky="e")
txt_default_address_frame.grid(row=16, column=1)

txt_defad = StringVar()
txt_defad_yes = ttk.Radiobutton(txt_default_address_frame, text = 'Yes', variable=txt_defad, value='Y')
txt_defad_yes.pack(side=LEFT)
txt_defad_no = ttk.Radiobutton(txt_default_address_frame, text = 'No', variable=txt_defad, value='N')
txt_defad_no.pack(side=LEFT)

frm_buttons=tkinter.Frame()
frm_buttons.pack(fill=tkinter.X, ipadx=5, ipady=5)

	#Function Definition
def handle_submit(event):
	print('Inputting data into the database')
	fname=txt_fname.get()
	fname=fname.upper()
	mname=txt_mname.get()
	mname=mname.upper()
	lname=txt_lname.get()
	lname=lname.upper()
	gender=txt_gender.get()
	email=txt_email.get()
	email=email.upper()
  	
	dob_year=year_dob.get()
	dob_month=month_dob.get()
	dob_day=day_dob.get()
	dob=dob_day+'-'+dob_month+'-'+dob_year
	
	cc_number=txt_ccno.get()
	cc_type=txt_cc_type.get()
	cc_y=year_cc_ecp.get()
	cc_m=month_cc_ecp.get()
	cc_d=day_cc_ecp.get()
	cc_exp=cc_y+'/'+cc_m+'/'+cc_d
	cvv=txt_cvv.get()
	def_cc=txt_default_card.get()

	address=txt_street_address.get()
	address=address.upper()
	city=txt_city.get()
	city=city.upper()
	state=txt_State.get()
	state=state.upper()
	billing=txt_billing.get()
	shipping=txt_shipping.get()
	defad=txt_defad.get()


	def user_profile(fname,mname,lname,address, city, state,billing,shipping,defad,dob,gender,cc_number,cc_type,cc_exp,cvv,def_cc,email):
		print("HERE IM GOING TO CREATE THE USER PROFILE")
		print("Connecting to the database")
		try:	
			#Connecting to Oracle Database
			connection=cx_Oracle.connect(user=os.getenv('db_user'), password=os.getenv('db_password'), dsn=os.getenv('db_host_db_name'))
			#connection=cx_Oracle.connect('*')
			print(connection.version)
			time_string=time.localtime()
			start_time=time.strftime("%d/%m/%Y",time_string)
			print("The starttime is: %s" %start_time)
			
			#Customer table
		
			cursor=connection.cursor()
			cursor.execute("""insert into customer values(CUST_ID_SEQ_MUNZER.NEXTVAL,
			:firstname,:middlename,:lastname,:gen_der,:d_ob,:e_mail)""",
			firstname=fname,
			middlename=mname,
			lastname=lname,
			gen_der=gender,
			d_ob=dob,
			e_mail=email)
			connection.commit()
			
			#Credit_Card table
			cursor.execute("""insert into Credit_Card values (CUST_ID_SEQ1_MUNZER.NEXTVAL, CC_ID_SEQ_MUNZER.NEXTVAL,
			:cc_number,:cc_type, :expiration, :cvv, :def_cc)""",
			cc_number=cc_number,
			cc_type=cc_type,
			expiration=cc_exp,
			cvv=cvv,
			def_cc=def_cc)
			connection.commit()

			#Demographics Table
			cursor.execute("""insert into demographics values (CUST_ID_SEQ2_MUNZER.NEXTVAL, DEM_ID_SEQ_MUNZER.NEXTVAL,
			:Street_address, :city, :state, :shipping, :billing, :Default_address)""",
			Street_address=address,
			city=city,
			state=state,
			shipping=shipping,
			billing=billing,
			Default_address=defad)
			connection.commit()
		except:
			return
 
	user_profile(fname,mname,lname,address,city,state,billing,shipping,defad,dob,gender,cc_number,cc_type,cc_exp,cvv,def_cc,email)

def handle_clear(event):
	print("The process was cancelled")
	exit()

btn_submit=tkinter.Button(master=frm_buttons, text="Submit")
btn_submit.pack(side=tkinter.RIGHT, ipadx=10)
btn_submit.bind("<Button-1>", handle_submit)

btn_cancel=tkinter.Button(master=frm_buttons, text="Cancel")
btn_cancel.pack(side=tkinter.RIGHT,ipadx=10)
btn_cancel.bind("<Button-1>", handle_clear)

#View tab
profile_view=ttk.Frame(View_tab)
profile_view.pack()
profile_view_btns=ttk.Frame(View_tab)
profile_view_btns.pack(fill='x',expand=True,ipadx=5, ipady=5)
lbl_email2=tkinter.Label(master=profile_view, text="Email Address")
txt_email2=tkinter.Entry(master=profile_view, width=30)
lbl_email2.grid(row=0, column=0, sticky="e")
txt_email2.grid(row=0, column=1)

def display_info():
	
	print("Connecting to the database")
	connection=cx_Oracle.connect(user=os.getenv('db_user'), password=os.getenv('db_password'), dsn=os.getenv('db_host_db_name'))
	email2=txt_email2.get()
	email2=email2.upper()
	#Fetching and Displaying customer Information
	cursor=connection.cursor()
	query = "select * from customer where Email = '%s'"%(email2)
	print(query)
	cursor.execute(query)
	rows = cursor.fetchone()
	print (rows)
	connection.commit()
	ttk.Label(profile_view, text='Customer Information', font='bold').grid(row=1, column=0, pady=5)
	Cust_row=2
	Cust_info=['Customer ID : ','First Name : ', ' Middle Intital : ', 'Last Name : ','Gender : ', 'Date of Birth : ', 'Email Address']
	for i in range(len(rows)):
		ttk.Label(profile_view, text=Cust_info[i]).grid(row=Cust_row,column=0)
		ttk.Label(profile_view, text=rows[i]).grid(row=Cust_row,column=1)
		Cust_row+=1
	
	#Fetching and Displaying credit Card Information
	cursor1 = connection.cursor()
	query1 = " select * from credit_card where cust_id = %s"%(rows[0])
	cursor1.execute(query1)
	rows1= cursor1.fetchone()
	cust_ccs=['Credit Card Id : ', 'Credit Card Number : ', 'Credit Card Type : ','Credit Card Expiration Date : ','Credit Card CVV Number','Default Credit Card : ']
	ttk.Label(profile_view, text='Credit Card Information', font='bold').grid(row=Cust_row, column=0, pady=5)
	Cust_row+=1
	#Hiding Credit Card numbers and showing only the last 4 digits
	for i in range(1,len(rows1)):
		text=cust_ccs[i-1]
		if i == 2:
			text_length=len(str(rows1[i]))
			Hide_loop=text_length-4
			new_text=''
			for m,n in enumerate(str(rows1[i])):
				if m<Hide_loop:
					new_text+="*"
				else:
					new_text+=n
			ttk.Label(profile_view,text=text).grid(row=Cust_row,column=0)
			ttk.Label(profile_view, text=new_text).grid(row=Cust_row,column=1)
			Cust_row+=1
		else:
			ttk.Label(profile_view,text=text).grid(row=Cust_row,column=0)
			ttk.Label(profile_view,text=rows1[i]).grid(row=Cust_row,column=1)
			Cust_row+=1

	#Fetching and Displaying Order History
	cursor2=connection.cursor()
	query2 = "SELECT * FROM ORDERS WHERE CUST_ID ={}".format(rows[0])
	cursor2.execute(query2)
	rows3 = cursor2.fetchall()
	ttk.Label(profile_view,text='Order History',font='bold').grid(row=Cust_row, column=0, pady=5)
	Cust_row+=1

	for i in rows3:
		cursor3 = connection.cursor()
		query3= "SELECT PRODUCT_NAME FROM PRODUCTS WHERE PROD_ID={}".format(i[5])
		cursor3.execute(query3)
		pname=cursor3.fetchone()
		i=list(i)
		i[1]=pname
		text=str(i)
		text=text.replace('[','')
		text=text.replace(']','')
		text=text.replace(',','')
		text=text.replace("'","")
		ttk.Label(profile_view,text=text).grid(row=Cust_row,column=0,pady=5,columnspan=6)
		Cust_row+=1

def cancel_profile_tab():
	print("This function was cancelled")
	exit()
check_profile_button=tk.Button(profile_view_btns,text='Submit',command=display_info)
check_profile_button.pack(side=tkinter.RIGHT, ipadx=10)
clear_profile_button=tk.Button(profile_view_btns,text='Cancel',command=cancel_profile_tab)
clear_profile_button.pack(side=tkinter.RIGHT, ipadx=10)

root.mainloop()
