# WinSearchManager

## Descrição

O **WinSearchManager** é uma ferramenta desenvolvida em Python para facilitar o gerenciamento da Pesquisa da Web do Windows (Web Search, Bing e Cortana) no menu Iniciar e na barra de tarefas do Windows. Com ele, você pode **ativar ou desativar** a pesquisa web de forma simples, rápida e segura, sem precisar editar o registro manualmente.

## Diferenciais

- **Automação de tarefas administrativas**: O programa executa comandos no registro do Windows automaticamente, poupando tempo e evitando erros manuais.
- **Interface simples via terminal**: Menu intuitivo para qualquer usuário.
- **Integração total com o Windows**: Utiliza bibliotecas Python para interagir diretamente com recursos do sistema operacional.
- **Distribuição fácil**: Com o PyInstaller, você pode gerar um executável (.exe) para rodar em qualquer máquina Windows, sem precisar instalar o Python.
- **Foco em privacidade e desempenho**: Permite desativar buscas na web feitas pelo menu Iniciar, reduzindo chamadas externas e deixando a pesquisa mais limpa.

## Bibliotecas Utilizadas

- `ctypes` e `subprocess`: Para interação com permissões administrativas e execução de comandos do sistema.
- `os` e `sys`: Para manipulação de arquivos e argumentos do sistema.
- `time`: Para controle de tempo nas mensagens.
- **PyInstaller**: Para empacotar o programa em um executável Windows.[file:77][web:89]

## Como funciona o script principal

O arquivo `exe.py` (ou `WinSearchManager/__init__.py` se estiver usando como pacote) contém toda a lógica do programa:

- Verifica se está sendo executado como administrador.
- Exibe um menu para o usuário escolher entre **desativar**, **ativar** a Web Search ou **sair**.
- Executa comandos no registro do Windows para alterar o comportamento da pesquisa web, Bing e Cortana.
- Reinicia o serviço de busca do Windows para aplicar as alterações.
- Solicita permissões elevadas automaticamente, se necessário.[file:78][file:79]

## Como gerar o executável com PyInstaller

1. **Instale as dependências** (se ainda não fez):

pip install -r requirements.txt

2. **Instale o PyInstaller** (caso ainda não esteja instalado):

pip install pyinstaller

ou, em ambientes com o launcher do Python no Windows:
py -m pip install pyinstaller

3. **Gere o executável** na raiz do projeto (onde está `exe.py` ou a pasta `WinSearchManager`):

Versão mais comum (Python padrão no PATH):

pyinstaller --onefile --console --icon=assets/websearch.ico --name=WinSearchManager exe.py

Usando o launcher `py` do Windows (útil quando há várias versões de Python instaladas):

py -m PyInstaller --onefile --console --icon=assets/websearch.ico --name=WinSearchManager exe.py

Chamando diretamente o interpretador (ex.: Python 3.12):

python -m PyInstaller --onefile --console --icon=assets/websearch.ico --name=WinSearchManager exe.py

Explicação dos parâmetros:

- `--onefile`: Gera um único arquivo executável.
- `--console`: Mantém o terminal aberto para exibir o menu e as mensagens.
- `--icon=assets/websearch.ico`: Define o ícone do executável.
- `--name=WinSearchManager`: Nome do executável gerado.[web:85][web:88]

4. O executável estará disponível na pasta `dist/` com o nome `WinSearchManager.exe`.

## Como usar

1. Execute o `WinSearchManager.exe` **como administrador**.
2. Escolha a opção desejada no menu:

- `[1]` Desativar Web Search / Bing / Cortana
- `[2]` Ativar Web Search / Bing / Cortana
- `[3]` Sair

Pronto! A pesquisa do Windows será configurada conforme sua escolha.

## Download

Se preferir, basta baixar o arquivo **WinSearchManager.exe** já pronto e usar normalmente, sem necessidade de instalar Python ou outras dependências.

Se você for programador e quiser criar o seu próprio gerenciador do seu jeito, o código é open source e pode ser modificado conforme suas necessidades.[file:77]

---

# **Atenção:** Sempre faça backup do sistema antes de modificar o registro

Tool to disable or enable Web Search, Bing and Cortana integration in Windows Search with a simple interface. (Ferramenta para desativar ou ativar a integração da Pesquisa da Web, Bing e Cortana no Windows Search de forma simples.)
