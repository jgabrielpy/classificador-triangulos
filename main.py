def classificar_triangulo(a, b, c):

    if a + b <= c or a + c <= b or b + c <= a:
        print("Os valores informados não formam um triângulo.")
    
    elif a == b == c:
        print("Triângulo Equilátero")
    
    elif a == b or a == c or b == c:
        print("Triângulo Isósceles")
    
    else:
        print("Triângulo Escaleno")


lado_a = float(input("Digite o lado A: "))
lado_b = float(input("Digite o lado B: "))
lado_c = float(input("Digite o lado C: "))

classificar_triangulo(lado_a, lado_b, lado_c)