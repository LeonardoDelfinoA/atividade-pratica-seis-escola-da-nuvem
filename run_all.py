import os
import runpy
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
modules = [
    'gerador_senhas.py',
    'random_user.py',
    'consulta_cep.py',
    'cotacao_moeda.py',
]


def main():
    if not sys.stdin.isatty():
        print('Modo nao interativo detectado. Este runner exige um terminal interativo.')
        return

    print('Executando exercicios da pasta atividade-pratica-seis-escola-da-nuvem\n')
    for m in modules:
        path = os.path.join(script_dir, m)
        print(f'--- Executando: {m} ---')
        runpy.run_path(path, run_name='__main__')
        print()


if __name__ == '__main__':
    main()
