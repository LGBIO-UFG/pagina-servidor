import csv

# Arquivos de entrada
softwares_csv = "docs/assets/data/softwares.csv"
conda_csv = "docs/assets/data/conda.csv"

# Arquivo de saída Markdown
md_file = "docs/index_softwares.md"


def gerar_tabela(caminho_csv, eh_conda=False):
    tabela = []
    
    # Define a chave da coluna e o cabeçalho da tabela dinamicamente
    coluna_nome = "ambiente" if eh_conda else "programa"
    titulo_coluna = "Ambiente" if eh_conda else "Programa"
    
    tabela.append(f"| {titulo_coluna} | Versão | Descrição | Repositório |")
    tabela.append("|----------|:------:|-----------|:-----------:|")

    with open(caminho_csv, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Busca pelo nome da coluna ('ambiente' ou 'programa'), com fallback seguro
            item_nome = row.get(coluna_nome, "").strip() or row.get("programa", "").strip() or row.get("ambiente", "").strip()

            # Ignora linhas vazias ou títulos de seção soltos
            if not item_nome or "###" in item_nome:
                continue

            versao = row.get("versao", "").strip() or "-"
            descricao = row.get("descricao", "").strip() or "-"

            # Formata o repositório como link Markdown com abertura em nova aba
            repo_url = row.get("repositorio", "").strip()
            if repo_url and repo_url.startswith("http"):
                repositorio = f'[:material-github: Link]({repo_url}){{ target="_blank" rel="noopener" }}'
            elif repo_url:
                repositorio = repo_url
            else:
                repositorio = "-"

            tabela.append(
                f"| **{item_nome}** | {versao} | {descricao} | {repositorio} |"
            )

    return "\n".join(tabela)


# Gera o conteúdo de ambas as tabelas
tabela_softwares = gerar_tabela(softwares_csv, eh_conda=False)
tabela_conda = gerar_tabela(conda_csv, eh_conda=True)

# Monta o arquivo Markdown completo
conteudo = f"""# __Lista de Programas__

Nesta página estão listados os softwares atualmente disponíveis globalmente no servidor do LGBio.

!!! note "Solicitação de Softwares"

    Caso necessite de um software que não esteja disponível nesta lista, solicite a instalação através do formulário disponível na página inicial.

!!! abstract inline end "Mapa da Página"
    [<u>Programas</u>](#programas)  
    [<u>Ambientes Conda</u>](#conda)  
    [<u>Acesso de Programas Pelo Navegador</u>](#navegador)  
    [<u>Como buscar por um programa no servidor?</u>](#buscar)  

<span id="programas"></span>

**:material-arrow-right-circle: Programas**

{tabela_softwares}

<br>

<span id="conda"></span>

**:material-arrow-right-circle: Ambientes Conda**

{tabela_conda}

<span id="navegador"></span>

**:material-web: Acesso de programas pelo navegador:**

- O **RStudio** pode ser acessado pelo navegador no endereço: [<u>lg.bio.br:8787</u>](http://lg.bio.br:8787/auth-sign-in?appUri=%2F){{ target="_blank" rel="noopener"}}
- O **JupyterHub** pode ser acessado pelo navegador no endereço: [<u>lg.bio.br:4949</u>](http://lg.bio.br:4949/hub/login?next=%2Fhub%2F){{ target="_blank" rel="noopener"}} 
- O **OpenPrimeR** pode ser acessado pelo navegador no endereço: [<u>lg.bio.br:3838</u>](http://lg.bio.br:3838/){{ target="_blank" rel="noopener"}}
- O **Galaxy** pode ser acessado pelo navegador no endereço: [<u>lg.bio.br:4949/galaxy</u>](http://lg.bio.br:4949/hub/galaxy){{ target="_blank" rel="noopener"}}

<br>

<span id="buscar"></span>

**:material-arrow-right-circle: Como buscar por um programa no servidor?**

Para fazer isso, você pode utilizar os seguintes comandos:

- *locate*: Caso o programa seja um executável e não algo instalado no servidor, você pode verificar sua localização usando o comando `locate`.

```bash
locate <nome_do_programa>
```

<p align="center">
    <img src="assets/images/locate.png" alt="locate" width="700">
</p>

- *which*: O comando `which` irá retornar o caminho para o programa, se ele estiver instalado no servidor.

```bash
which <nome_do_programa>
```

<p align="center">
    <img src="assets/images/which.png" alt="which" width="800">
</p>

- *type*: Funciona de maneira similar ao comando which.

```bash
type <nome_do_programa>
```

<p align="center">
    <img src="assets/images/type.png" alt="type" width="800">
</p>

- *dpkg*:

```bash
dpkg -l | grep <nome_do_programa>
```

<p align="center">
    <img src="assets/images/dpkg.png" alt="type" width="1000">
</p>

!!! note "Observação"
    Também é incentivado que você verifique com outros usuários se o programa está instalado/baixado em algum diretório do servidor. Você também pode verificar se o programa não se encontra no caminho: */home/lgbio/programas/*

<p align="right">
    <img src="assets/images/eecbio_menor.png" alt="INCT EECBio" width="150">
</p>

<p style="text-align: center; font-size: 0.8em; color: var(--md-default-fg-color--light);">
© 2026 • LGBio • Universidade Federal de Goiás
</p>
"""

# Salva o arquivo .md final em UTF-8
with open(md_file, "w", encoding="utf-8") as file:
    file.write(conteudo)

print("Página de Softwares e Ambientes Conda atualizada com sucesso!")