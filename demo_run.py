"""Demo não interativo para os scripts de atividade-pratica-seis-escola-da-nuvem.
Este arquivo chama funções diretamente (sem exigir TTY) e imprime resultados de exemplo.
"""

import sys
import traceback

# Adiciona a pasta atual no sys.path para garantir imports funcionem
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gerador_senhas import gerar_senha
from random_user import buscar_usuario_aleatorio
from consulta_cep import consultar_cep
from cotacao_moeda import consultar_cotacao


def run_demo():
    print('Demo não interativo — resultados de exemplo:\n')

    # 1) Gerador de senhas
    try:
        senha = gerar_senha(tamanho=16, usar_simbolos=True)
        print('1) Gerador de senhas:')
        print(f'   Senha (16 chars, com simbolos): {senha}\n')
    except Exception as e:
        print('1) Gerador de senhas: erro ->', e)
        traceback.print_exc()
        print()

    # 2) Random User
    try:
        print('2) Random User:')
        res = buscar_usuario_aleatorio()
        if res is None:
            print('   Falha ao buscar usuario (conexao/API)')
        else:
            nome, email, pais = res
            print(f'   Nome: {nome}')
            print(f'   Email: {email}')
            print(f'   Pais: {pais}')
        print()
    except Exception as e:
        print('   Erro:', e)
        traceback.print_exc()
        print()

    # 3) Consulta CEP
    try:
        print('3) Consulta CEP (exemplo 01001000):')
        cep_res = consultar_cep('01001000')
        if cep_res is None:
            print('   Falha ao consultar CEP (inexistente ou requisicao)')
        else:
            logradouro, bairro, cidade, uf = cep_res
            print(f'   Logradouro: {logradouro}')
            print(f'   Bairro: {bairro}')
            print(f'   Cidade: {cidade}')
            print(f'   UF: {uf}')
        print()
    except Exception as e:
        print('   Erro:', e)
        traceback.print_exc()
        print()

    # 4) Cotacao moeda
    try:
        print('4) Cotacao de moeda (USD-BRL):')
        cot = consultar_cotacao('USD-BRL')
        if cot is None:
            print('   Falha ao consultar cotacao (moeda inexistente ou requisicao)')
        else:
            atual, alta, baixa, datahora = cot
            print(f'   Valor atual: R$ {atual:.4f}')
            print(f'   Maxima: R$ {alta:.4f}')
            print(f'   Minima: R$ {baixa:.4f}')
            print(f'   Ultima atualizacao: {datahora}')
        print()
    except Exception as e:
        print('   Erro:', e)
        traceback.print_exc()
        print()


if __name__ == '__main__':
    run_demo()
