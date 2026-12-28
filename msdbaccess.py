"""Access a Microsoft Access database"""
import pyodbc

DEST = '/mnt/chromeos/MyFiles/Downloads'
CONNECT_STR = r"DRIVER={Microsoft Access Driver (*.mdb)};/mnt/chromeos/MyFiles/Downloads/Database1.mdb;"
cnxn = pyodbc.connect(CONNECT_STR)

pass
