from supabase import create_client, Client 


URL = "https://yyhwmmjqekmgsshsrylo.supabase.co"
KEY = "sb_publishable_mkS-V688aQxoNSW4GawWEg_86Fk3-bM"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electronico: ")
password = input("Crea una nueva contraeña (mínimo 6 caracteres): ")


try:
    respuesta = supabase.auth.sign_up({"email": correo, "password": password})
    
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correo de verificación a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrió un error al registrar:", error)
