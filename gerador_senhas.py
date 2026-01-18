# Gerador de senhas aleatorias

import random
import string
import sys


def gerar_senha(tamanho=12, usar_simbolos=True):
    if tamanho <= 0:
        raise ValueError('Tamanho deve ser maior que 0')
    chars = string.ascii_letters + string.digits
    if usar_simbolos:
        chars += '!@#$%^&*()-_=+[]{};:,.<>?'
    return ''.join(random.choice(chars) for _ in range(tamanho))


def main():
    if not sys.stdin.isatty():
        print('Modo nao interativo. Execute este script em um terminal interativo para gerar senhas.')
        return

    try:
        tamanho = int(input('Tamanho da senha desejada: ').strip())
    except ValueError:
        print('Entrada invalida, usando tamanho 12', flush=True)
        tamanho = 12
    use_symbols = input('Usar simbolos? (s/n): ').strip().lower() in ('s', 'sim', 'y', 'yes')

    senha = gerar_senha(tamanho, use_symbols)
    print(f'Senha gerada: {senha}', flush=True)


if __name__ == '__main__':
    main()
