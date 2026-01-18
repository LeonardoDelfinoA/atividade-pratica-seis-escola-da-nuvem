# Consulta cotacao usando AwesomeAPI (moedas em relacao ao BRL)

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


def consultar_cotacao(moeda_codigo):
    # moeda_codigo: por exemplo 'USD-BRL', 'EUR-BRL'
    url = f'https://economia.awesomeapi.com.br/json/last/{moeda_codigo}'
    try:
        data = http_get_json(url)
        key = moeda_codigo.replace('-', '')
        if key not in data:
            return None
        info = data[key]
        # campos: 'bid' (valor atual), 'high', 'low', 'create_date'
        return float(info.get('bid')), float(info.get('high')), float(info.get('low')), info.get('create_date')
    except Exception:
        return None


def main():
    if not sys.stdin.isatty():
        print('Modo nao interativo. Execute este script em um terminal interativo para consultar cotacao.')
        return

    codigo = input('Codigo da moeda (ex: USD-BRL): ').strip().upper()
    res = consultar_cotacao(codigo)
    if res is None:
        print('Falha ao consultar cotacao (moeda inexistente ou erro de requisicao)')
    else:
        atual, alta, baixa, datahora = res
        print(f'Valor atual: R$ {atual:.4f}')
        print(f'Maxima: R$ {alta:.4f}')
        print(f'Minima: R$ {baixa:.4f}')
        print(f'Ultima atualizacao: {datahora}')


if __name__ == '__main__':
    main()
