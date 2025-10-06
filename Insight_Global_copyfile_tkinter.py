#!/usr/bin/python

import tkinter
import sys
import os
import shutil
import datetime
import time
import cx_Oracle

#Creating a window using tk function in the tkinter module
window=tkinter.Tk()
window.title("Backup Entry Form")

#Create a new frame 
frm_form=tkinter.Frame(relief=tkinter.SUNKEN, borderwidth=1)
frm_form.pack()
#Create label and text boxes for Source Directory
lbl_source_dir=tkinter.Label(master=frm_form, text="Source Directory")
txt_source_dir=tkinter.Entry(master=frm_form, width=30)
lbl_source_dir.grid(row=0, column=0, sticky="e")
txt_source_dir.grid(row=0, column=1)

#Creating the label and text box for Destination Directory
lbl_dest_dir=tkinter.Label(master=frm_form, text="Dest Directory")
txt_dest_dir=tkinter.Entry(master=frm_form, width=30)
lbl_dest_dir.grid(row=1, column=0, sticky="e")
txt_dest_dir.grid(row=1, column=1)

#Creating the label and text box for Runner
lbl_runner=tkinter.Label(master=frm_form, text="Runner")
txt_runner=tkinter.Entry(master=frm_form, width=30)
lbl_runner.grid(row=2, column=0, sticky="e")
txt_runner.grid(row=2, column=1)

#Creating the label and text box for Backup Type
lbl_backup_type=tkinter.Label(master=frm_form, text="Backup Type")
txt_backup_type=tkinter.Entry(master=frm_form, width=30)
lbl_backup_type.grid(row=3, column=0, sticky="e")
txt_backup_type.grid(row=3, column=1)

frm_buttons=tkinter.Frame()
frm_buttons.pack(fill=tkinter.X, ipadx=5, ipady=5)

#Function Definition
def run_backup():
	try:
		if backup_type == "D":
			print("HERE IM GOING TO RUN MY BACKUP FUNCTION")
			#Connecting to Oracle Database
			connection=cx_Oracle.connect(user=os.getenv('DB_USER'), password="*", dsn="*")
			#connection=cx_Oracle.connect('*)
			print(connection.version)
			time_string=time.localtime()
			start_time=time.strftime("%d/%m/%Y",time_string)
			print("The starttime is: %s" %start_time)
	
			#Execute SQL statment
			cursor=connection.cursor()
			cursor.execute("""insert into directory_tracking values(:original,:dest,:run_ner,to_date(:starting_time,\'DD/MM/YY HH:MI:SS\'), to_date(:ending_time,\'DD/MM/YY HH:MI:SS\'))""",
			original=source_dir, 
			dest=dest_dir,
			run_ner=runner,
			starting_time=start_time,
			ending_time='')
			connection.commit()
			#Shutil copytree
			shutil.copytree(source_dir,dest_dir)
			#The ending time in the directory tracking table needs to be updated. PLEASE COMMIT AFTER UPDATE!!
			#Reminder: Please Rerun the local time function to get the latest time for ending time 
	except cx_Oracle.DatabaseError as e:
		print("Error occured while inserting into database", e)
		
	

def handle_clear(event):
	print("The process was cancelled")
	exit()
def handle_submit(event):
	print("This calls the file or directory copy function")
	source_dir, dest_dir, runner, backup_type=txt_source_dir.get(), txt_dest_dir.get(), txt_runner.get(), txt_backup_type.get()
	print("The Source Directory is: %s" %(source_dir))
	print("The Destination Directory is: %s"%(dest_dir))
	print("The Runner is: %s"%(runner))
	print("The Backup Type is: %s" %(backup_type))
	print("Now calling the Backup function")
	run_backup()

btn_submit=tkinter.Button(master=frm_buttons, text="Submit")
btn_submit.pack(side=tkinter.RIGHT, ipadx=10)
btn_submit.bind("<Button-1>", handle_submit)
btn_cancel=tkinter.Button(master=frm_buttons, text="Cancel")
btn_cancel.pack(side=tkinter.RIGHT,ipadx=10)
btn_cancel.bind("<Button-1>", handle_clear)


window.mainloop()

