# Consulta CEP via ViaCEP

import sys

try:
    import requests
except Exception:
    requests = None

import json


def http_get_json(url, timeout=5):
    if requests is not None:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    from urllib.request import urlopen, Request
    req = Request(url, headers={'User-Agent': 'python-urllib'})
    with urlopen(req, timeout=timeout) as r:
        return json.load(r)


def consultar_cep(cep):
    cep_limpo = ''.join(c for c in cep if c.isdigit())
    if len(cep_limpo) != 8:
        raise ValueError('CEP invalido')
    url = f'https://viacep.com.br/ws/{cep_limpo}/json/'
    try:
        data = http_get_json(url)
        if 'erro' in data:
            return None
        return data.get('logradouro'), data.get('bairro'), data.get('localidade'), data.get('uf')
    except Exception:
        return None


def main():
    if not sys.stdin.isatty():
        print('Modo nao interativo. Execute este script em um terminal interativo para consultar CEP.')
        return

    cep = input('Digite o CEP (somente numeros ou com formato): ').strip()
    res = None
    try:
        res = consultar_cep(cep)
    except ValueError as e:
        print(f'Erro: {e}')
        return
    if res is None:
        print('Falha ao consultar CEP (cep inexistente ou erro de requisicao)')
    else:
        logradouro, bairro, cidade, uf = res
        print(f'Logradouro: {logradouro}')
        print(f'Bairro: {bairro}')
        print(f'Cidade: {cidade}')
        print(f'UF: {uf}')


if __name__ == '__main__':
    main()
