import psutil
from scripts import get_authenticode_sign

new_string = 'C:\\User'
def ls_of_process():
    for proc in psutil.process_iter(['exe']):
        #print(proc.info['exe'])
        if str(proc.info['exe']).startswith('C'):
            get_authenticode_sign(proc.info['exe'])

def main():
    try:
        print(f"--|Se inició el proceso de busqueda de No Autenticados|--\n-se dará aviso al terminar la busqueda..")
        ls_of_process()
        print("--|El proceso de busqueda a finalizado|--")
        #get_authenticode_sign()
    except psutil.AccessDenied:
        print(f"No se pudo acceder a un proceso: {psutil.AccessDenied.name}")
    except psutil.NoSuchProcess:
        print(f"No se encontró un proceso: {psutil.NoSuchProcess.name}")


if __name__ == "__main__":
    main()