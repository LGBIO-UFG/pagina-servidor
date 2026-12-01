# __Transferência de arquivos entre o seu computador e o servidor__
---

_Tutorial elaborado por: Héctor Romão e Renata Dias_   
_Última atualização em: 01/12/2026, por Jomal Filho_  

---
!!! abstract inline end "Mapa do Manual"
    [<u>Ambiente</u>](index_manual.md#ambiente)  
    [<u>Dicas</u>](index_manual.md#dicas)  
    [<u>Principais comandos</u>](index_manual.md#comandos)  
    [<u>Exemplos de uso</u>](index_manual.md#exemplos)  
    [<u>Transferência de arquivos</u>](index_transferencia_arquivos.md)  
    [<u>Mais material</u>](#mais)

!!! note "LEMBRE-SE"
    O servidor não foi feito para armazenar arquivos. Se você terminou de rodar as suas análises, transfira os arquivos intermediários para o seu computador ou HD externo e libere espaço para os outros usuários. E **JAMAIS** salve arquivos de uso pessoal no servidor.

**:material-swap-horizontal: FileZilla: o jeito mais simples de transferir arquivos**

:material-numeric-1-circle: Para os usuários de todos os sistemas operacionais, é recomendado que seja feito o download do programa FileZilla Client pelo [<u>link</u>](https://filezilla-project.org/download.php?type=client){ target="_blank" rel="noopener"}.

<p align="center">
    <img src="assets/images/filezilla.png" alt="filezilla" width="700">
</p>

<p style="text-align: center; font-size: 0.9em; color: var(--md-default-fg-color--light);">
<b>Figura 1</b> - Interface do FileZilla.
</p>

:material-numeric-2-circle: Após instalado, seu acesso será feito pela interface gráfica do programa, colocando os dados descritos na figura a seguir:

<p align="center">
    <img src="assets/images/filezilla2.png" alt="filezilla2" width="600">
</p>

<p style="text-align: center; font-size: 0.9em; color: var(--md-default-fg-color--light);">
<b>Figura 2</b> - Insira todas as informações descritas na figura, lembrando de trocar os seus dados de login nos itens 2 e 3.
</p>

:material-numeric-3-circle: Ao acessar, você terá um ambiente assim:

<p align="center">
    <img src="assets/images/filezilla3.png" alt="filezilla3" width="800">
</p>

<p style="text-align: center; font-size: 0.9em; color: var(--md-default-fg-color--light);">
<b>Figura 3</b> - Janela do Filezilla após a conexão com o servidor.
</p>

:material-numeric-4-circle: Você poderá transferir os arquivos do seu computador para o servidor selecionando-os na parte esquerda da tela e arrastando-os com o mouse para a parte direita e vice-versa (ou então arrastando de uma janela aberta no seu computador para o espaço na parte direita da tela do Filezilla).

!!! warning "Atenção"
    Se você estava com o FileZilla aberto enquanto criou um novo arquivo no seu computador ou no servidor, aperte o ícone de *refresh* :material-refresh: para atualizar a página, para que você possa ver esses novos arquivos na tela.

<br>

**:material-swap-horizontal: Pelo próprio terminal**

É possível transferir arquivos entre o computador e o servidor (e vice-versa) através do protocolo *scp*. Este protocolo utiliza o comando `scp`, seguido de argumentos que indicam o login e IP do servidor, pasta de origem do arquivo + nome do arquivo, e pasta de destino do arquivo. Assim:

```bash
scp seulogin@lg.bio.br:<pasta_de_origem/nome_do_arquivo> <pasta_de_destino>
```
Lembre-se que a origem e o destino dependem de onde você está executando o comando e para onde deseja transferir os arquivos (*i.g.*, o servidor ou computador). Abaixo, demonstraremos a transferência de arquivos do **servidor para o seu computador**. 

:material-numeric-1-circle: Primeiramente, identifique o caminho completo de onde o arquivo a ser transferido está, utilizando o comando `pwd`:

```bash
testtemp@lgbio-ProLiant-DL580-Gen10:~/test$ pwd
/media/hd2/testtemp/test
```
Então, copie este caminho selecionando o texto e clicando com o botão direito do mouse.

:material-numeric-2-circle: Deslogado do servidor, ainda na interface de linha de comando (CMD/Terminal), digite o comando, o caminho que você copiou na etapa anterior, o nome do arquivo desejado e o caminho da pasta de destino no seu computador.

<p align="center">
    <img src="assets/images/scp1.png" alt="scp1" width="800">
</p>

:material-numeric-3-circle: Aperte "Enter" e digite sua senha.

<p align="center">
    <img src="assets/images/scp2.png" alt="scp2" width="800">
</p>

:material-numeric-4-circle: Seus arquivos estarão na pasta indicada.

<p align="center">
    <img src="assets/images/scp3.png" alt="scp3" width="900">
</p>

:material-numeric-5-circle: Para fazer a transferência reversa (do seu computador para o servidor), inverta a ordem dos argumentos. Assim:

```bash
scp C:/Users/Notbook/Desktop/test/test.tmp testtemp@lg.bio.br:/media/hd2/testtemp
```

<br>

<span id="mais"></span>

**:material-arrow-right-circle: Mais material!!**

<div class="texto-justificado" markdown="1">

Além de encontrar pela internet diversos outros comandos e dicas úteis para o dia a dia no terminal, nós também disponibilizamos um tutorial completo de Bash/Linux para Bioinformática através da página do [<u>Programa de Formação em Bioinformática (PRO-BIOINFO)</u>](https://lgbio-ufg.github.io/PRO-BIOINFO/cursos/index.html){ target="_blank" rel="noopener"}. Lá você também encontra outros cursos completos de Bioinformática. Aproveite!

</div>

<p align="right">
    <img src="assets/images/eecbio_menor.png" alt="INCT EECBio" width="150">
</p>

<p style="text-align: center; font-size: 0.8em; color: var(--md-default-fg-color--light);">
© 2026 • LGBio • Universidade Federal de Goiás
</p>