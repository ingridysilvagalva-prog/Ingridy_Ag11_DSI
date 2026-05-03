from colorama import Fore, Style, init

# iniciar o colorama
init(autoreset=True)

# lista com os níveis do reservatório
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# função que define a cor de cada nível
def cor_do_nivel(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE

# simulação do sistema
for i in range(1, 6):
    cor = cor_do_nivel(i)
    mensagem = niveis[i - 1]
    print(cor + mensagem + Style.RESET_ALL)