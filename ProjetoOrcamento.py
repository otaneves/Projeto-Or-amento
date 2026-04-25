import csv

def ler_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número válido.")

class Imovel:
    def __init__(self):
        self.valor = 0

    def calcular(self):
        return 0


class Apartamento(Imovel):
    def calcular(self):
        self.valor = 700

        quartos = ler_int("Quantos quartos (1 ou 2)? ")
        if quartos == 2:
            self.valor += 200

        garagem = input("Deseja garagem? (S/N): ").strip().upper()
        if garagem == 'S':
            self.valor += 300

        criancas = input("Possui crianças? (S/N): ").strip().upper()
        if criancas == 'N':
            self.valor *= 0.95

        return self.valor


class Casa(Imovel):
    def calcular(self):
        self.valor = 900

        quartos = ler_int("Quantos quartos (1 ou 2)? ")
        if quartos == 2:
            self.valor += 250

        garagem = input("Deseja garagem? (S/N): ").strip().upper()
        if garagem == 'S':
            self.valor += 300

        return self.valor


class Estudio(Imovel):
    def calcular(self):
        self.valor = 1200

        vagas = ler_int("Quantas vagas deseja (mínimo 2)? ")
        if vagas >= 2:
            self.valor += 250
            if vagas > 2:
                self.valor += (vagas - 2) * 60
        else:
            print("Aplicando mínimo de 2 vagas.")
            self.valor += 250

        return self.valor


class Orcamento:
    def __init__(self):
        self.valor = 0
        self.contrato = 2000

    def gerar_csv(self,x):
        with open("orcamento.csv", "w", newline="") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["Parcela", "Valor"])

            for i in range(1, 13):
                if i <= x:
                    writer.writerow([i, (self.valor+(self.contrato/x))])
                else:
                    writer.writerow([i, self.valor])

    def escolher_imovel(self):
        while True:
            print("\n1 - Apartamento")
            print("2 - Casa")
            print("3 - Estúdio")

            escolha = input("Escolha: ").strip()

            if escolha == '1':
                return Apartamento()
            elif escolha == '2':
                return Casa()
            elif escolha == '3':
                return Estudio()
            else:
                print("Opção inválida.")

    def executar(self):
        imovel = self.escolher_imovel()
        self.valor = imovel.calcular()

        if self.valor is None:
            print("Erro no cálculo.")
            return

        while True:
            try:
                print ("O valor do contrato é de R$2000, podendo ser parcelado em até 5x.")
                for  c in range(1,6):
                    print(f"\nR${2000/c:.2f} {c}x")
                parcela = int(input ("Deseja parcelar em quantas vezes? "))
                break
            except ValueError:
                print("Digite uma resposta valida")
        print("\n=== RESULTADO ===")
        print(f"Aluguel mensal: R$ {float(self.valor):.2f}")
        print(f"Contrato ({parcela}x): R$ {self.contrato / parcela:.2f}")

        self.gerar_csv(parcela)
        print("CSV gerado com sucesso!")


# EXECUÇÃO
sistema = Orcamento()
sistema.executar()