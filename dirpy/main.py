from urllib.parse import urlparse, urljoin
from colorama import Fore
from pathlib import Path
from os import system, name
import whois
import socket
import requests
import traceback
import argparse
import logging


parser = argparse.ArgumentParser(
    description="Dirpy 1.6 | Author: Vortex\n" \
    "Dirpy is a directory enumeration and recognition tool."
)

parser.add_argument('--option', help="Choose the scan type.")
parser.add_argument('-d', help="Site domain, do not use URL.")
parser.add_argument('-w', help="Path to the wordlist.")
parser.add_argument('-l', help="File name.log, type [no] to not create")
arg = parser.parse_args()

if arg.l == None:
    logging.basicConfig(level=logging.INFO,
    format="%(asctime)s ~ %(levelname)s ~ %(message)s",
    handlers=[
        logging.StreamHandler()
])
else:
    name = ''.join(arg.l)
    logging.basicConfig(level=logging.INFO,
        format="%(asctime)s ~ %(levelname)s ~ %(message)s",
        handlers=[
            logging.FileHandler(name, encoding="utf-8"),
            logging.StreamHandler()
    ])

header = {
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

def scrap_scheme(url: str, timeout: float = 3.0) -> str:
    try:
        url = url.strip()
        if not url:
            logging.critical('URL VAZIA')
    except ValueError:
        logging.critical('Unbearable format use string!')
    except Exception:
            traceback.print_exc()

    parsed = urlparse(url)
    if parsed.scheme in ("http", "https"):
        return url

    host_and_path = url
    https_url = f"https://{host_and_path}"
    http_url = f"http://{host_and_path}"

    try:
        resp = requests.get(https_url, allow_redirects=True, timeout=timeout, headers=header)
        final_scheme = urlparse(resp.url).scheme if resp else None

        if resp and resp.status_code < 400 and final_scheme == "https":
            return resp.url
        if resp and final_scheme == "http":
            return resp.url
    except requests.exceptions.SSLError:
        logging.warning('SSL error')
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

def site_whois(domain):
    try:
        w = whois.whois(domain)
        return w
    except Exception as e:
        print(f'Whois Error: {e}')
        return None

def clear():
    system("cls" if name == "nt" else "clear")

def server_grabbin(url):
    req = requests.get(url, headers=header, timeout=1)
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
            url = arg.d
            if not url:
                logging.error('URL EMPTY')
                break
            return url
        except ValueError:
                logging.error('UNSUPPORTED VARIABLE')
                continue      
        except Exception:
                limpar()
                traceback.print_exc()
                exit()

def mount_url(domain=str, itens=str):
    url = urljoin(domain,itens)
    return url

def caminho_wordlist(caminho):

    lista = []
        
    base = Path(__file__).resolve().parent

    while True:
        try:
            arquivo = base / caminho
            with open(arquivo, 'r', encoding='utf-8') as f:
                    for linha in f:
                        linha2 = linha.strip()
                        lista.append(linha2)
            return lista
        except FileNotFoundError:
            logging.error('File Not Found')
            exit()
        except ValueError:
            logging.error('Unbearable format use string!')
            exit()
        except Exception:
            e = traceback.print_exc()
            logging.critical(f'FATAL ERROR:{e}')

def scan(url=str, itens=str):

    try:
        resp = requests.get(
        url + itens, 
        headers=header, 
        timeout=2, 
        allow_redirects=False
        )
        
        if resp.status_code is None:
            logging.critical('Connection failure')
            return 'Connection failure'
        return resp.status_code
    
    except TimeoutError:
        logging.error("TimeoutError")

def op_1(url1):
    try:  
        try:
            final_url = scrap_scheme(url1) 
            ip_url = ip(final_url)
        except ValueError:
            logging.critical('Unbearable format use string!')
            exit()
        except Exception as e:
            clear()
            logging.critical(f'Error Creating URL: {e}')
            exit()
        while True:
            caminhos = arg.w
            lista = caminho_wordlist(caminhos)
            if not caminhos:
                 logging.critical('PATH VAZIO!')
                 continue
            break
        
        clear()

        head = server_grabbin(final_url)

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

        print('*DIRPY 1.6 \n *Autor Vortex')
        print('='*60)
        print('INFO ALVO')
        logging.info(f'~ Site:{final_url} = [{ip_url}] \n ~ Server:[{head}]')
        print('='*60)
        logging.info('METHOD TYPE [GET]')

        logging.info(f'Site: {final_url}, IP: {ip_url}, Server: {head}')

        for itens in lista:
                resposta = scan(final_url, itens)

                if resposta == 200:
                    logging.info(f'[+] Directory found {itens}, status: {resposta}')
                elif resposta in (301, 302, 307, 308):
                    logging.info(f'[~] Redirect page {itens}, status:{resposta}')
                elif resposta in (403, 405, 501):
                    logging.info(f'Forbidden/Unauthorized (possible protected dir) {itens}, status:{resposta}')
                elif resposta == 404:
                    logging.info(f'[~] Page Not found {final_url}{itens}, status:{resposta}')
                else:
                    logging.info(f'[~] {final_url}{itens}:{resposta}')

        print(Fore.WHITE + '='*60)
        w = site_whois(final_url)
        if w == None:
            logging.error("")
        else:
            logging.info(w)
             
    except KeyboardInterrupt:
        logging.error('Intermediate process: KeyboardInterrupt')
    except Exception:
        logging.error(traceback.print_exc())

def main():
    try:
        select = ''.join(arg.option)
        if select == None:
            logging.error("Arg --option Empty")
        elif select == '1':
            clear()
            url1 = url()
            op_1(url1)
        else:
            logging.error('OPTION NOT FOUND!')

    except KeyboardInterrupt:
        logging.error('Intermediate process: KeyboardInterrupt')
    except Exception:
        logging.error(traceback.print_exc())
    except TypeError:
        logging.error("Type_error, use a int number!")

if __name__ == "__main__":
    main()