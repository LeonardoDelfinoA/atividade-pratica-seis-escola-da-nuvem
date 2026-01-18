# Consulta Random User Generator API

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
    # fallback para urllib
    from urllib.request import urlopen, Request
    from urllib.error import URLError, HTTPError
    req = Request(url, headers={'User-Agent': 'python-urllib'})
    with urlopen(req, timeout=timeout) as r:
        return json.load(r)


def buscar_usuario_aleatorio():
    url = 'https://randomuser.me/api/'
    try:
        data = http_get_json(url)
        user = data['results'][0]
        nome = f"{user['name']['title']} {user['name']['first']} {user['name']['last']}"
        email = user['email']
        pais = user['location']['country']
        return nome, email, pais
    except Exception:
        return None


def main():
    if not sys.stdin.isatty():
        print('Modo nao interativo. Execute este script em um terminal interativo para buscar usuario.')
        return

    # Pedir confirmacao ao usuario antes de realizar a requisicao
    prompt = input("Pressione Enter para buscar um usuario aleatorio (ou digite 'sair' para cancelar): ").strip().lower()
    if prompt in ('s', 'n', 'sair', 'cancelar'):
        print('Operacao cancelada pelo usuario.')
        return

    print('Buscando usuario aleatorio...')
    res = buscar_usuario_aleatorio()
    if res is None:
        print('Falha ao buscar usuario (verifique sua conexao)')
    else:
        nome, email, pais = res
        print(f'Nome: {nome}')
        print(f'Email: {email}')
        print(f'Pais: {pais}')


if __name__ == '__main__':
    main()
