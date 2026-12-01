# __Manual do Usuário do Servidor__
---

_Tutorial elaborado por: Héctor Romão e Renata Dias_   
_Última atualização em: 30/11/2026, por Jomal Filho_  

---

!!! abstract inline end "Mapa do Manual"
    [<u>Ambiente</u>](#ambiente)  
    [<u>Dicas</u>](#dicas)  
    [<u>Principais comandos</u>](#comandos)  
    [<u>Exemplos de uso</u>](#exemplos)  
    [<u>Transferência de arquivos</u>](index_transferencia_arquivos.md)  
    [<u>Mais material</u>](index_transferencia_arquivos.md#mais)

<div class="texto-justificado" markdown="1">
Este manual contém alguns comandos utilizados no terminal e dicas para auxiliá-lo na sua jornada durante o uso do Servidor. Sinta-se à vontade para nos enviar sugestões e dúvidas, para que possamos melhorar ainda mais a nossa comunicação.
</div>

## __Navegação pelo Servidor: Introdução, dicas e principais comandos__

Não há interface visual no servidor, portanto, devemos digitar detalhadamente todos os processos que desejamos executar.

<span id="ambiente"></span>

**:material-arrow-right-circle: Ambiente**

<div class="texto-justificado" markdown="1">
O ambiente no servidor é composto por **pastas, arquivos e programas**. A interação com esses elementos é feita através da escrita de um comando, após o caracter `$`, seguido pela tecla “Enter” para a confirmação. 
</div>

<p align="center">
    <img src="assets/images/ambiente.png" alt="ambiente" width="500">
</p>

<p style="text-align: center; font-size: 0.9em; color: var(--md-default-fg-color--light);">
<b>Figura 1</b> - Exemplo do uso do comando "ls" no terminal. Note que o "$" indica o início da linha de comando, sinalizando que o terminal está pronto para receber instruções.
</p>

<span id="dicas"></span>

**:material-arrow-right-circle: Dicas**

Alguns sinais representam determinadas funcionalidades no ambiente do servidor:

| **Sinal** | **Funcionalidade** |
| :---: | --- |
| `*` | Caractere coringa. Você pode utilizar para representar qualquer caractere, permitindo assim o acesso a múltiplos arquivos |
| `.` | Indicador de pasta atual |
| `../` | Indicador para a pasta acima na hierarquia  |
| `-` | Sinal que representa um argumento. Diversos comandos expressam novas funções de acordo com a indicação de um argumetno |
| `|` | Indica que o resultado da atual linha de comando será utilizado no próximo comando |
| `>` | Indica que o resultado de um comando será escrito em um arquivo |
| `<` | Indica que o elemento escrito posteriormente será usado como argumento |

<span id="comandos"></span>

**:material-arrow-right-circle: Principais comandos**

| **Comando** | **Função** |
| :---: | --- |
| `ls` | Lista os itens presentes na sua pasta atual |
| `pwd` | Indica o caminho até a pasta atual |
| `cd` | Transiciona entre as pastas |
| `less` | Abre uma janela para a leitura de  arquivos (mais funções) |
| `more` | Abre uma janela para a leitura de  arquivos |
| `tail` | Exibe as últimas linhas de um arquivo |
| `head` | Exibe as primeiras  linhas de um arquivo |
| `cat` | Abre arquivo de texto na janela atual |
| `nano` | Abre arquivo de texto para edição |
| `cp`  | Copia um arquivo ou diretório |
| `mv` | Move um arquivo ou diretório |
| `rm` | Remove um arquivo ou diretório. |
| `mkdir` | Cria um novo diretório. |
| `rmdir` |  Remove um diretório vazio |

<span id="exemplos"></span>

**:material-arrow-right-circle: Exemplos de uso**

??? tip "ls"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ ls
    test.tmp
    ```

    É possível utilizar argumentos juntamente ao `ls` para realizar tarefas especificas. 
    ??? tip "argumentos"
        - `-a`: Lista todos os arquivos, incluindo os arquivos ocultos (que iniciam com “.”).
        <p align="left">
            <img src="assets/images/ls-a.png" alt="ls-a" width="700">
        </p>

        - `-l`: Lista os arquivos em formato de tabela, com informações detalhadas sobre cada arquivo, como permissões, proprietário, grupo, tamanho e data de modificação.
        <p align="left">
            <img src="assets/images/ls-l.png" alt="ls-l" width="500">
        </p>

        - `-r`: Lista os arquivos em ordem reversa.
        <p align="left">
            <img src="assets/images/ls-r.png" alt="ls-r" width="400">
        </p>

        - `-lh`: Exibe os tamanhos dos arquivos em um formato mais amigável ao usuário.
        <p align="left">
            <img src="assets/images/ls-lh.png" alt="ls-lh" width="500">
        </p>

        - `-t`: Lista os arquivos em ordem de data de modificação.
        ```bash
        testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ ls -t
        ```

        - `-S`: Lista os arquivos em ordem de tamanho.
        ```bash
        testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ ls -S
        ```

        - `-d`: Lista apenas diretórios.
        ```bash
        testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ ls -d
        ```

??? tip "pwd"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ pwd
    /media/hd2/testtemp/test
    ```

??? tip "cd"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ cd test2/
    ```

    No comando acima, estamos mudando da pasta atual (*test*) para a pasta *test2*. É importante que *test2* esteja dentro da pasta atual, caso contrário, podemos retornar para a pasta anterior usando `../`
    ```bash
    #../ Significa voltar para uma página anterior
    #/. Indica a pasta atual
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ cd ../
    ```

??? tip "less"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ less <caminho_e_arquivo_desejado> <outros_arquivos_se_desejado>
    ```

    <p align="left">
            <img src="assets/images/less1.png" alt="less1" width="500">
        </p>
    <p align="left">
        <img src="assets/images/less2.png" alt="less2" width="500">
    </p>

    O comando `less` abrirá uma visualização em uma nova janela. Você poderá navegar e utilizar as seguintes opções:
    ??? tip "Opções"
        | **Tecla** | **Ação** |
        | --- | --- |
        | **Enter** | Avançar uma página |
        | **b** | Voltar uma página |
        | **g** | Ir para o início do arquivo |
        | **G** | Ir para o final do arquivo |
        | **/texto** | Pesquisar por texto |
        | **:número do arquivo** | Navegar para um arquivo |
        | **q** | Sair do less |

??? tip "more"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ more <caminho_e_arquivo_desejado> <outros_arquivos_se_desejado>
    ```

    <p align="left">
        <img src="assets/images/more.png" alt="more" width="500">
    </p>

    O comando more abre o arquivo no mesmo ambiente, portanto, podemos avançar na leitura apertando “Enter”.
       <p align="left">
        <img src="assets/images/more-enter.png" alt="more-enter" width="300">
    </p>

??? tip "tail"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ tail -n <num_de_linhas> <caminho_e_arquivo_desejado>
    ```
    
    <p align="left">
        <img src="assets/images/tail.png" alt="tail" width="500">
    </p>

??? tip "head"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ head -n <num_de_linhas> <caminho_e_arquivo_desejado>
    ```
    
    <p align="left">
        <img src="assets/images/head.png" alt="head" width="500">
    </p>

??? tip "cat"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ cat <caminho_e_arquivo_desejado>
    ```
    
    <p align="left">
        <img src="assets/images/cat.png" alt="cat" width="500">
    </p>

??? tip "nano"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ nano <caminho_e_arquivo_desejado>
    ```
    
    <p align="left">
        <img src="assets/images/nano.png" alt="nano" width="500">
    </p>

    Na tela do nano possuímos diversas opções e podemos navegar no texto usando as setas direcionais:
    ??? tip "Opções"
    <p align="center">
        <img src="assets/images/nano-setas.png" alt="nano-setas" width="700">
    </p>

??? tip "cp"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ cp <caminho_e_arquivo_desejado> <pasta_destino>
    ```
    
    <p align="left">
        <img src="assets/images/cp.png" alt="cp" width="500">
    </p>
    No comando acima estamos copiando o arquivo *test.tmp* da pasta atual (*test*) para a pasta *test2*.

    ??? tip "Opções"
        Abaixo, estamos copiando o arquivo *test.tmp*, localizado na pasta anterior, para a pasta *test3* localizada dois níveis acima na hierarquia.
        <p align="left">
            <img src="assets/images/cp-2.png" alt="cp-2" width="600">
        </p>

        Para copiar diretórios (pastas), é necessário utilizar o argumento `-r` (*recursively copy*) após o comando `cp`.
        <p align="left">
            <img src="assets/images/cp-r.png" alt="cp-r" width="400">
        </p>

??? tip "mv"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ mv <caminho_e_arquivo_desejado> <pasta_destino>
    ```    

    ??? tip "Dica"
        O comando  `mv` também pode ser utilizado para renomear arquivos e diretórios:
        ```bash
        testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ mv <nome_atual> <novo_nome>
        ```

        <p align="left">
            <img src="assets/images/mv.png" alt="mv" width="400">
        </p>

??? tip "rm"
    !!! danger "ATENÇÃO"
        Tenha **MUITO CUIDADO** ao utilizar o comando `rm`, pois os arquivos são **irrecuperáveis**. Uma vez deletados, não será possível refazer a ação. **SEMPRE REVISE** o caminho e o nome do arquivo que deseja remover. 
    
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ rm <caminho_e_arquivo_desejado>
    ```   

??? tip "mkdir"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ mkdir <nome_da_nova_pasta>
    ```

??? tip "rmdir"
    ```bash
    testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ rmdir <nome_da_pasta_desejada>
    ```

:material-chevron-double-right: [<u>Seguir para Transferência de Arquivos</u>](index_transferencia_arquivos.md)

<p align="right">
    <img src="assets/images/eecbio_menor.png" alt="INCT EECBio" width="150">
</p>

<p style="text-align: center; font-size: 0.8em; color: var(--md-default-fg-color--light);">
© 2026 • LGBio • Universidade Federal de Goiás
</p>