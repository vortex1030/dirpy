from urllib.parse import urlparse, urljoin
from colorama import Fore
from pathlib import Path
from os import system, name
import whois
import socket
import requests
import sys
import traceback
import argparse

parser = argparse.ArgumentParser(
    description="Dirpy 1.5 | Author: Vortex\n" \
    "Dirpy is a directory enumeration and recognition tool."
)

parser.add_argument('--option', help="Escolhe o tipo de scan")
parser.add_argument('-u', help="Url do site")
parser.add_argument('-w', help="Seleciona a Wordlist")


arg = parser.parse_args()

log = []

heade = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64; rv:152.0) "
        "Gecko/20100101 Firefox/152.0"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "image/avif,image/webp,image/png,image/svg+xml,*/*;q=0.8"
    ),
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.7,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "DNT": "1",
    "Sec-GPC": "1"
}

def ensure_scheme_probe(url: str, timeout: float = 3.0) -> str:
    try:
        url = url.strip()
        if not url:
            print('URL VAZIA')
    except ValueError:
        print('Formato insuportavel use str')
    except Exception:
            traceback.print_exc()

    parsed = urlparse(url)
    if parsed.scheme in ("http", "https"):
        return url

    host_and_path = url
    https_url = f"https://{host_and_path}"
    http_url = f"http://{host_and_path}"

    try:
        resp = requests.get(https_url, allow_redirects=True, timeout=timeout, headers=heade)
        final_scheme = urlparse(resp.url).scheme if resp else None

        if resp and resp.status_code < 400 and final_scheme == "https":
            return resp.url
        if resp and final_scheme == "http":
            return resp.url
    except requests.exceptions.SSLError:
        pass
    except requests.RequestException:
        pass

    try:
        resp = requests.get(http_url, allow_redirects=True, timeout=timeout)
        if resp.status_code >= 400:
            resp = requests.get(http_url, allow_redirects=True, timeout=timeout)
        if resp and resp.status_code < 400:
            return resp.url
    except requests.RequestException:
        pass

    return https_url

def who(domain):
    try:
        w = whois.whois(domain)
        return w
    except Exception as e:
        print(f'Erro na Consulta WHOIS: {e}')
        return None

def limpar():
    system("cls" if name == "nt" else "clear")

def log_list(name):

    base = Path(__file__).resolve().parent
    arquivo = base / name
    if Path(name).is_dir():
        return f'{name} é um diretorio'
    elif Path(name).exists():
        return f'{name} ja existe'
    else:
        with open(arquivo, "w") as f:
            f.write('\n'.join(log))
        return 'Log criada'

def grabb(url):
    req = requests.get(url, headers=heade, timeout=1)
    return req.headers.get("Server")

def ip(url):
    try:
        host = urlparse(url).hostname
        if host == None:
            host = url
        return socket.gethostbyname(host)
    except socket.gaierror:
        return ("Erro de Socket, Serviço não reconhecido")
    except Exception:
        return(traceback.print_exc())


def url(url=str):
    while True:
        try:
            url = arg.u
            if not url:
                print('URL VAZIA!')
                break
            return url
        except ValueError:
                print('VARIAVEL NAO SUPORTADA')
                continue      
        except Exception:
                limpar()
                traceback.print_exc()
                sys.exit()

def montar(domain=str, itens=str):
    url = urljoin(domain,itens)
    return url

def caminho_wordlist(caminho):

    lista = []
        
    base = Path(__file__).resolve().parent

    while True:
        try:
            arquivo = base / caminho
            print(arquivo)

            with open(arquivo, 'r', encoding='utf-8') as f:
                    for linha in f:
                        linha2 = linha.strip()
                        lista.append(linha2)
            return lista
        except FileNotFoundError:
            print('File Not Found')
            sys.exit()
        except ValueError:
            print('O conteudo dever ser uma string!')
            sys.exit()
        except Exception:
            traceback.print_exc()

def scan(url=str, itens=str):

    resp = requests.get(
    url + itens, 
    headers=heade, 
    timeout=2, 
    allow_redirects=False
    )
    
    if resp.status_code is None:
        return "Falha na Conexão"
    return resp.status_code

def select1(url1):
    try:  
        try:
            final_url = ensure_scheme_probe(url1) 
            ip_url = ip(final_url)
        except ValueError:
            print('O conteudo dever ser uma string!')
            sys.exit()
        except Exception:
            limpar()
            print('Erro ao Criar URL')
            traceback.print_exc()

        while True:
            caminhos = arg.w
            lista = caminho_wordlist(caminhos)
            if not caminhos:
                 print('PATH VAZIO!')
                 continue
            break
        
        limpar()
        
        print('Deixe em branco caso nao queira log')
        nome_log = input('Nome do arquivo .log:')

        limpar()

        head = grabb(final_url)

        print(Fore.GREEN + r"""
        888 88e   ,e,                           
        888 888b   "  888,8, 888 88e  Y8b Y888P 
        888 8888D 888 888 "  888 888b  Y8b Y8P  
        888 888P  888 888    888 888P   Y8b Y   
        888 88"   888 888    888 88"     888    
                            888         888    
                            888         888    
        """)
        print((Fore.WHITE + 'DIRPY >:D \n'))

        print('*DIRPY 1.5 \n *Autor Vortex')
        print('='*60)
        print('INFO ALVO')
        print(f'~ Site:{final_url} = [{ip_url}] \n ~ Server:[{head}]')
        print('='*60)
        print('METHOD GET')

        log.append(f'Site: {final_url}, IP: {ip_url}, Server: {head}')

        for itens in lista:
                resposta = scan(final_url, itens)

                if resposta == 200:
                    print(Fore.GREEN + f'[+] Directory found [/{itens}] status:', resposta )
                    log.append(f'[+] Directory found {itens}, status: {resposta}')
                elif resposta in (301, 302, 307, 308):
                    print(Fore.BLUE + f'[~] Redirect page [/{itens}], status:', resposta)
                    log.append(f'[~] Redirect page {itens}, status:{resposta}')
                elif resposta in (403, 405, 501):
                    print(Fore.RED + f'Forbidden/Unauthorized (possible protected dir) [/{itens}], status:', resposta )
                    log.append(f'Forbidden/Unauthorized (possible protected dir) {itens}, status:{resposta}')
                elif resposta == 404:
                    print(Fore.YELLOW + f'[~] Page Not found [/{itens}], status:{resposta}')
                    log.append(f'[~] Page Not found {final_url}{itens}, status:{resposta}')
                else:
                    print(Fore.BLACK + f'[~] {final_url} [/{itens}]:', resposta)
                    log.append(f'[~] {final_url}{itens}:{resposta}')

        print(Fore.WHITE + '='*60)
        w = who(final_url)
        print(Fore.GREEN + w)

        if nome_log == '':
            sys.exit()
        else:
            rp = log_list(nome_log)
            print(rp)
             
    except KeyboardInterrupt:
        print('Intermediate process: KeyboardInterrupt')
    except Exception:
        print(traceback.print_exc())

try:
    select = ''.join(arg.option)

    if select == '1':
        limpar()
        url1 = url()
        select1(url1)
    else:
        print('OPçÃO NAO ENCONTRADA !')

except KeyboardInterrupt:
    print('Intermediate process: KeyboardInterrupt')
except Exception:
    print(traceback.print_exc())