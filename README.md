# Lyrics Typewriter Effect

Este é um script simples em Python que exibe letras de música no terminal com um efeito de "máquina de escrever", onde cada caractere aparece um de cada vez.

## Como Funciona

O script utiliza a biblioteca `time` do Python para criar pausas entre a impressão de cada caractere de uma linha da música.

1.  **`print_lyrics_with_effect(lyrics_data)`**: Esta é a função principal que recebe uma lista de dados da letra.
2.  **Estrutura de Dados**: A letra da música é armazenada em uma lista chamada `song_lyrics`. Cada item nessa lista é uma tupla contendo duas informações:
    - O texto da linha da música (uma `string`).
    - O tempo de atraso em segundos entre cada caractere (um `float`).
3.  **Loop de Impressão**: A função percorre cada linha da lista. Para cada linha, um segundo loop percorre cada caractere, imprimindo-o na tela e fazendo uma pequena pausa (`time.sleep()`) antes de imprimir o próximo.

## Como Usar

Para executar o script, você precisa ter o Python instalado em sua máquina.

1.  Abra um terminal ou prompt de comando.
2.  Navegue até a pasta onde o arquivo `musica2.py` está salvo.
3.  Execute o seguinte comando:

    ```bash
    python musica2.py
    ```

## Como Customizar

A customização é feita diretamente no arquivo `musica2.py`, na seção `--- ÁREA DE CUSTOMIZAÇÃO ---`.

```python
# --- ÁREA DE CUSTOMIZAÇÃO ---
song_lyrics = [
    ("Primeira linha da sua música", 0.05),
    ("Segunda linha da música", 0.07),
    # Adicione mais linhas aqui...
]
```

-   **Para alterar a letra**: Modifique o texto dentro das aspas `""`.
-   **Para alterar a velocidade**: Altere o número após a vírgula. Um número menor (ex: `0.03`) torna a digitação mais rápida, enquanto um número maior (ex: `0.1`) a torna mais lenta.
-   **Para adicionar ou remover linhas**: Simplesmente adicione ou remova tuplas `("texto", numero)` da lista `song_lyrics`.


## Como sincronizar
Recomento colocar um video no youtube e marcar uma minutagem, com isso voce pode ir alterando os valores e velocidade para conseguir melhorar o efeito de sincronização.