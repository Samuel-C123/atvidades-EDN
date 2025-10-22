import string
import unicodedata

def eh_palindromo(texto: str) -> str:
    
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    
    
    texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
    
    
    if texto_limpo == texto_limpo[::-1]:
        return "Sim"
    else:
        return "Não"