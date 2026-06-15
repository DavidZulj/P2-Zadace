def pozdrav(ime):
    return f"Pozdrav {ime}!"

dobrodosao = lambda ime: f"Dobrodošao {ime}!"

def ispisi(funkcija):
    print(funkcija("David"))

ispisi(pozdrav)
ispisi(dobrodosao)
