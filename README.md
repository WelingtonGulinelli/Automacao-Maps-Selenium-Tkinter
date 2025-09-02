# Automação Maps + Selenium + Tkinter

Este projeto realiza automações utilizando Selenium para manipulação de mapas, com interface gráfica desenvolvida em Tkinter.

## Funcionalidades
- Automatização de tarefas em mapas (Google Maps ou similares)
- Interface gráfica amigável para facilitar o uso
- Extração e manipulação de dados automatizada
- Print da Consulta salva no diretorio

## Estrutura do Projeto
- `app.py`: Arquivo principal que executa a interface gráfica e integra as automações.
- `Chrome.py`: Módulo responsável pela configuração e controle do navegador Chrome via Selenium.
- `GetData.py`: Módulo para extração e manipulação de dados.


## Pré-requisitos
- Python 3.13 ou superior
- Google Chrome instalado
- [ChromeDriver](https://sites.google.com/chromium.org/driver/) compatível com a versão do seu Chrome

## Instalação
1. **Clone o repositório:**
   ```bash
   git clone https://github.com/WelingtonGulinelli/Automacao-Maps-Selenium-Tkinter.git
   cd "Maps + Selenium + Tkinter"
   ```
2. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python3.13 -m venv venv
   source venv/bin/activate
   ```
3. **Instale as dependências:**
   ```bash
   pip install selenium tk
   ```
4. **Baixe o ChromeDriver:**
   - Faça o download do ChromeDriver compatível com sua versão do Chrome.
   - Extraia o executável e coloque-o no mesmo diretório do projeto ou adicione ao PATH do sistema.

## Como rodar a automação
1. Certifique-se de que o ChromeDriver está acessível.
2. Execute o arquivo principal:
   ```bash
   python3.13 app.py
   ```
3. Siga as instruções na interface gráfica para utilizar as funcionalidades da automação.

## Observações
- Caso encontre erros relacionados ao Selenium ou ao ChromeDriver, verifique se as versões do Chrome e do ChromeDriver são compatíveis.
- Para instalar dependências adicionais, utilize o comando `pip install <nome_do_pacote>` dentro do ambiente virtual.

---

Desenvolvido por Welington Gulinelli.
# Automacao-Maps-Selenium-Tkinter
