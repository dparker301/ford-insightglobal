#!/usr/bin/python

#### Backup_Oracle_Database_Schemas_Vers_1.9
#### Creator if script: Dewayne Parker


#### importing modules
import os  
import sys
import shutil
import time
import datetime
import logging
import subprocess
#from stack_emails import send_mail
from log import stack_logging


#### Declaring function
def F_D_BACKUP(SRC,DST,RUNNER,TS):
	TS=datetime.datetime.now().strftime("%Y%m%d%H%M%S")
	logfile=("/backup/*/{}/LOG/{}/F_D_BACKUP.log").format(RUNNER,TS)
	log_file_dir=os.path.dirname(logfile)
	toemail='mr.leonard.parker@gmail.com'

	if not os.path.exists(log_file_dir):
		os.makedirs(log_file_dir)

	stack_logging(logfile)    
	logging.critical("Logging Start_Time: {}".format(TS))
	logging.info("Starting f_d_backup function...")
	logging.info("The basename is: {}".format(os.path.basename(SRC)))
	logging.info("This script was ran with user prompts")

	if os.path.isfile(SRC):
		tmdir=os.path.join(DST, RUNNER, 'FILE', TS)
		dstdir=os.path.join(DST, RUNNER, 'FILE')
        
		print("File selected to be copied: {} ".format(os.path.basename(SRC)))
		try:
			os.makedirs(tmdir, exist_ok=True)
			shutil.copy(SRC, tmdir)
			os.chmod(dstdir,0o700)
			logging.info("INFO MESSAGE; copying file to {} complete.".format(dstdir))
			print("Copy completed and folder permissions changed.")
			print("The directory {} was created.".format(dstdir))
			#send_mail("File backup Success: by Dewayne","File {} was successfully copied to {} directory".format(SRC,dstdir))
		except:
			print("Directory failed to create.")
			logging.error("error","F_D_BACKUP file copy failed {} to {}.".format(SRC,dstdir))
			#send_mail("CRITICAL MESSAGE; file copy failed. Check log{}".format(logfile))
            
	elif os.path.isdir(SRC):
		tmdir=os.path.join(DST, RUNNER, 'DIRECTORY', TS)
		dstdir=os.path.join(DST, RUNNER, 'DIRECTORY')
		logfile=("*/{}/LOG/{}/F_D_BACKUP.log").format(RUNNER,TS)
		log_file_dir=os.path.dirname(logfile)
		filename=os.path.basename(SRC)
		fulltsdir=os.path.join(tmdir, filename)

		print("Directory selected to be copied: {} ".format(os.path.basename(SRC)))
		try:
			shutil.copytree(SRC, fulltsdir)
			logging.info("INFO MESSAGE; Copying directory from {} to {} complete.".format(SRC,tmdir))
			#send_mail("Directory backup Success: by Dewayne","Folder {} was successfully copied to {} directory".format(os.path.basename(SRC),tmdir)
			print("The directory was copied successful. Check log at {}".format(SRC,logfile))
		except:
			logging.critical("CRITICAL","Copy failed.")
			print("Copy failed! Please troubleshoot.")
			#send_mail("CRITICAL MESSAGE; Directory backup  failed. Check log{}".format(logfile))
	else:
		print("Please provide appropriate entries.")
		logging.critical("CRITICAL MESSAGE; F_D_BACKUP Function failed")
		#send_mail("CRITICAL MESSAGE; F_D_BACKUP Function failed")  


def database_backup(SCHEMA,DATABASE,RUNNER,TS):
	TS=datetime.datetime.now().strftime("%Y%m%d%H%M%S")
	PRAC_DIR=""*"
	SCRIPTS=""*"
	DB_PATH=""*"
	PRAC_DIR="*"
	PARFILE=""*"
   
 
	with open(PARFILE, 'w') as fh:
		fh.write("USERID=' / as sysdba'\n")
		fh.write("SCHEMAS={}\n".format(SCHEMA))
		fh.write("DUMPFILE={}_dump_{}.dmp\n".format(SCHEMA,TS))
		fh.write("LOGFILE={}_dump_{}.log\n".format(SCHEMA,TS))
		fh.write("DIRECTORY=DATAPUMP_{}\n".format(RUNNER))
	fh.close()
	
	try:
		os.popen(". {}".format(DB_PATH))
		os.popen("expdp parfile={}".format(PARFILE))

	except:
		print("Copy failed! Please troubleshoot.")
    

#Main Body
if __name__=="__main__":
	TS=datetime.datetime.now().strftime("%Y%m%d%H%M%S")
	PRAC_DIR=""*"
	ACTION=sys.argv[1]
    
	if ACTION == "F_D_BACKUP":
		if len(sys.argv) == 5:
			SRC=str(sys.argv[2])
			DST=str(sys.argv[3])
			RUNNER=str(sys.argv[4])
		else:
			SRC=str(input("Please enter your source file path: ")) 
			DST=str(input("Please enter your destination path: ")) 
			RUNNER=str(input("Please enter your runner name: "))        
			F_D_BACKUP(SRC,DST,RUNNER,TS)
        

	elif ACTION == "database_backup":
		if len(sys.argv) == 5:
			SCHEMA=str(sys.argv[2])
			DATABASE=str(sys.argv[3])
			RUNNER=str(sys.argv[4])
		else:
			SCHEMA=str(input("Please enter your schema: "))  
			DATABASE=str(input("Please provide database name: "))
			RUNNER=str(input("Please enter your runner name: "))
			database_backup(SCHEMA,DATABASE,RUNNER,TS)
	else:
		logging.critical("CRITICAL MESSAGE;Function selection failed")
        
