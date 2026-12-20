Organizador de Downloads

Script em Python que organiza a pasta Downloads em subpastas por categoria:
Programas, Imagens, Compactados e Outros.

Como funciona

1. Lista os arquivos da pasta Downloads e mostra a categoria de cada um
2. Pede confirmação antes de mover qualquer arquivo
3. Cria as pastas de categoria, se ainda não existirem
4. Move cada arquivo para a sua pasta, sem apagar nada e sem sobrescrever
   arquivos que já existam no destino

Como usar

Requer Python 3.10 ou mais novo. No terminal, dentro da pasta do projeto:

    python organizador.py

O que aprendi fazendo este projeto

- Trabalhar com pastas e arquivos usando `pathlib`
- Dicionários para mapear extensões para categorias
- Mostrar um plano e pedir confirmação antes de alterar arquivos
- Depurar erros de indentação