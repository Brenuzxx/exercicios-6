frase = input("Digite uma frase ").lower() .strip()

qtd_a= frase.count("a")

primeira = frase.find("a")

ultima = frase.rfind ("a")

print(f"Sua frase Contém {qtd_a} letras a ")

print(f"A primeira letra é {primeira}")

print(f"A ultima letra é {ultima}")