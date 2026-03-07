import conn.db_mysql
import conn.db_nosql
import modulos.nerdin
import services.webscrapper

#import modulos.nerdin
#import services.webscrapper

#chamarei a função de acordo e no final será criado um json, esse json será montado pelo website.

print("Insira opções! \n 1 - Website nerdin \n 2 - Website riovagas.")
if int(input()) != 0:
    print("execução de codigo")

#conexao com banco
conn.db_mysql.connect("SHOW TABLES")

#webscrapper
services.webscrapper.add_url(modulos.nerdin.nerdin_url())

#modulo nerdin
modulos.nerdin.nerdin_url()
