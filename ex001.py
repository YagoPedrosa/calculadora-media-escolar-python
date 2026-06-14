def ler_nota(numero_nota):
    while True:
        entrada = input(f"Digite a {numero_nota}a nota: ").replace(",", ".")

        try:
            nota = float(entrada)
        except ValueError:
            print("Informe uma nota valida entre 0 e 10.")
            continue

        if 0 <= nota <= 10:
            return nota

        print("Informe uma nota valida entre 0 e 10.")


def inicio():
    notas = []

    print("Calculadora de media escolar")
    print()

    for i in range(4):
        notas.append(ler_nota(i + 1))

    media = sum(notas) / len(notas)

    print()
    print("Notas informadas:")

    for i, nota in enumerate(notas, start=1):
        print(f"Nota {i}: {nota:.1f}")

    print()
    print(f"A media e: {media:.1f}")


if __name__ == "__main__":
    inicio()
