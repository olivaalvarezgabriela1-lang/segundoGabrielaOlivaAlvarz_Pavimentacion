from clases.herencia2.pavimentadora import Pavimentadora
from clases.herencia2.RodilloCompactador import RodilloCompactador

def main():
    pv= Pavimentadora ("","","","","")
    print(pv)
    pv.iniciar()
    pv.detener()
    pv.mostrarInformación()
    pv.pavimentar()
    
    rc=RodilloCompactador ("Pavimentadora","MV001","15000KG","Activa","3.5")
    print(rc)
    rc.iniciar()
    rc.detener()
    rc.mostrarInformación()
    rc.compactar()
    
if __name__ == "__main__":
    main()