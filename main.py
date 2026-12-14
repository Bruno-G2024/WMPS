import psutil
import os
from scripts import get_authenticode_sign
from hash_func import take_hash
from api_request import get_api_request
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")

def ls_of_process()-> list[str]:
    ls_of_notauthenticode_sign = []
    for proc in psutil.process_iter(['exe']):
        #print(proc.info['exe'])
        if str(proc.info['exe']).startswith('C'):
            ls_of_notauthenticode_sign.append(get_authenticode_sign(proc.info['exe']))
    return ls_of_notauthenticode_sign

def main():
    try:
        print(f"--|Se inició el proceso de busqueda de No Autenticados|--\n-se dará aviso al terminar la busqueda..")
        ls_of_notauthenticated_process = ls_of_process()
        convert_to_set = set(ls_of_notauthenticated_process)
        ls_of_notauthenticated_process = list(convert_to_set)
       # print(ls_of_notauthenticated_process)

        if ls_of_notauthenticated_process != None:
            for exe_path in ls_of_notauthenticated_process:
                if exe_path == None:
                    continue
                print(get_api_request(take_hash(exe_path), api_key))
        else:
            print('No se encontraron archivos No Autenticados mediante firma digital')
        print("--|El proceso de busqueda a finalizado|--")
        #get_authenticode_sign()
    except psutil.AccessDenied:
        print(f"No se pudo acceder a un proceso: {psutil.AccessDenied.name}")
    except psutil.NoSuchProcess:
        print(f"No se encontró un proceso: {psutil.NoSuchProcess.name}")

if not api_key:
    print("ERROR: No se insertó una api_key antes de iniciar el programa")
else:
    if __name__ == "__main__":
        main()