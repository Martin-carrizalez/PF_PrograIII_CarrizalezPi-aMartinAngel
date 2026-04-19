import requests
from bs4 import BeautifulSoup
import time

class WikiWorker:
    def __init__(self):
        self._url = 'https://es.wikipedia.org/wiki/Anexo%3ACompa%C3%B1%C3%ADas_del_S%26P_500'
    
    @staticmethod    
    def extraer_simbolos_de_compañias(paginahtml):
        soup=BeautifulSoup(paginahtml, 'lxml') #lxml es un parser de HTML, es más rápido que el parser por defecto de Python
        #Extraigamos la talba del html
        tabla=soup.find(id='constituents')
        #para evitar errores
        if not tabla:
            print("No se encontró la tabla de compañías en la página.")
            return 
        #defininimos una lista con todas las filas(horizontales)
        filastabla=tabla.find_all('tr')
        
        #Definimos uan funcion que imprima los simbolos de las acciones en cada renglon o fila
        for fila in filastabla[1:]:
            simbolo=fila.find('td').text.strip('\n') #strip() elimina los espacios en blanco al inicio y al final del texto
            yield simbolo #regresa elemnto por elemento

    def simbolos_SP_500(self):
        hd={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36'}
        r=requests.get(self._url, headers=hd)
        if r.status_code != 200:
            print(f"Error al acceder a la página: {r.status_code}")
            return
        paginahtml=r.text
        yield from self.extraer_simbolos_de_compañias(paginahtml)

#wiki = WikiWorker()   
#for simbolo in wiki.simbolos_SP_500():
    #print(simbolo)
    #time.sleep(0.1) #pausa de 0.1 segundos entre cada símbolo para evitar sobrecargar el servidor de Wikipedia