# Github: AllvesMatteus

import os
import sys
import ctypes
import subprocess
import time

def is_admin():
    """Verifica se o script está sendo executado como administrador"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def run_as_admin():
    """Reexecuta o script com privilégios de administrador"""
    script = os.path.abspath(sys.argv[0])
    params = " ".join([f'"{arg}"' for arg in sys.argv[1:]])
    cmd = f'Start-Process "python" -ArgumentList \'"{script}" {params}\' -Verb runAs'
    subprocess.call(['powershell', '-Command', cmd])

def desativar_web_search():
    """Desativa Bing, pesquisa web e Cortana no Windows Search"""
    print("\nDesativando Web Search / Bing / Cortana...")

    comandos = [
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v DisableWebSearch /t REG_DWORD /d 1 /f',
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v ConnectedSearchUseWeb /t REG_DWORD /d 0 /f',
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v AllowCortana /t REG_DWORD /d 0 /f',
        r'reg add "HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Search" /v BingSearchEnabled /t REG_DWORD /d 0 /f',
        r'reg add "HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Search" /v CortanaConsent /t REG_DWORD /d 0 /f',
        r'reg add "HKLM\SOFTWARE\Microsoft\Windows Search" /v SetupCompletedSuccessfully /t REG_DWORD /d 0 /f'
    ]

    for comando in comandos:
        os.system(comando)

    os.system("powershell -Command \"Stop-Service WSearch -Force; Start-Service WSearch\"")

    print("Web Search desativada com sucesso.\n")
    time.sleep(2)

def ativar_web_search():
    """Ativa Bing, pesquisa web e Cortana no Windows Search"""
    print("\nAtivando Web Search / Bing / Cortana...")

    comandos = [
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v DisableWebSearch /t REG_DWORD /d 0 /f',
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v ConnectedSearchUseWeb /t REG_DWORD /d 1 /f',
        r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v AllowCortana /t REG_DWORD /d 1 /f',
        r'reg add "HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Search" /v BingSearchEnabled /t REG_DWORD /d 1 /f',
        r'reg add "HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Search" /v CortanaConsent /t REG_DWORD /d 1 /f',
        r'reg add "HKLM\SOFTWARE\Microsoft\Windows Search" /v SetupCompletedSuccessfully /t REG_DWORD /d 1 /f'
    ]

    for comando in comandos:
        os.system(comando)

    os.system("powershell -Command \"Stop-Service WSearch -Force; Start-Service WSearch\"")

    print("Web Search ativada com sucesso.\n")
    time.sleep(2)

def menu():
    """Menu principal"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("===================================")
        print(" GERENCIAR WEB SEARCH - WINDOWS")
        print("===================================\n")
        print("[1] DESATIVAR Web Search / Bing / Cortana")
        print("[2] ATIVAR Web Search / Bing / Cortana")
        print("[3] SAIR\n")
        print("Github: AllvesMatteus")

        opcao = input("\nDigite sua opção: ")

        if opcao == "1":
            desativar_web_search()
        elif opcao == "2":
            ativar_web_search()
        elif opcao == "3":
            break
        else:
            print("Opção inválida.")
            input("Pressione Enter para continuar...")

if __name__ == "__main__":
    if not is_admin():
        print("Solicitando permissões de administrador...")
        run_as_admin()
        sys.exit()

    menu()
