import hashlib

def take_hash(path: str) -> str|None:
    # This should be the format of the path to analize: 'C:\\Users\\UserName\\Desktop\\r_service.exe'
    if path != None:
        try:
            with open(path, "rb") as f:
                digest = hashlib.file_digest(f, "sha256")

            return digest.hexdigest()
            #print(digest.hexdigest())
        except PermissionError as pe:
            print(f"No se puede abrir el archivo solicitado porque no se tiene el permiso requerido. {pe}")
        except FileNotFoundError as fne:
            print(f"No se encontró el archivo solicitado. {fne}")
    #return 'No se pudo obtener el proceso ni su respectivo HASH'