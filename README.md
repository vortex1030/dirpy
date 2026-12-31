# DIRPY

<p align="center">
  <img src="assets/banner.png" width="600" alt="DIRPY banner">
</p>

<p align="center">
  A lightweight web directory enumeration tool written in Python.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Focus-Web%20Security-red" alt="Focus: Web Security">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-lightgrey" alt="Platform: Linux and Windows">
</p>

---

## About

**DIRPY** sends HTTP GET requests to a target website using a wordlist and identifies possible directories and files from the response status codes.

This project was created for **learning Python development and web security**.

## Features

* Wordlist-based directory and file enumeration
* HTTP and HTTPS support
* Web server detection through HTTP headers
* HTTP status code analysis
* Colored terminal output
* Request timeouts and error handling

## Requirements

* Python 3.10+
* `requests`
* `colorama`
* `python-whois`

## Installation

```bash
git clone https://github.com/vortex1030/DIRPY.git
cd DIRPY
pip install -r requirements.txt
```

On Windows, use `python` instead of `python3` in the commands below.

## Usage

```bash
python3 dirpy.py --option <type> -d <domain> -w <wordlist> -l <logfile>
```

| Argument          | Description                                                |
|-------------------|------------------------------------------------------------|
| `--option OPTION` | Scan type to run.                                          |
| `-d D`            | Target domain. Use the domain only, not a full URL.        |
| `-w W`            | Path to the wordlist file.                                 |
| `-l L`            | Log file name (e.g. `name.log`). Use `no` to skip the log. |

### Example

```bash
python3 dirpy.py --option 1 -d www.example.com -w wordlist.txt -l example.log
```

## Example Output

```text
*DIRPY 1.6
*Author Vortex
============================================================
TARGET INFORMATION

~ Site: https://example.com = [93.xxx.xxx.xxx]
~ Server: [nginx]

============================================================
METHOD GET

[+] Directory found /admin, status: 200

[~] Redirect page /login, status: 302

Forbidden/Unauthorized /private status: 403
```

## HTTP Status Codes

| Status Code                | Reported as                     |
|----------------------------|---------------------------------|
| `200`                      | Directory or file found         |
| `301`, `302`, `307`, `308` | Redirect detected               |
| `403`, `405`, `501`        | Forbidden or protected resource |
| `404`                      | Not found                       |

## Project Structure

```text
DIRPY/
├── dirpy.py
├── requirements.txt
├── README.md
└── assets/
    └── banner.png
```

## Roadmap

* [ ] Multithreaded scanning
* [ ] Custom file extensions
* [ ] Result export
* [ ] Progress bar
* [ ] WAF detection
* [ ] Multiple target scanning
* [ ] Better wordlist management

## Disclaimer

DIRPY was created for **educational purposes only**. Do not use it against systems without proper authorization. The user is responsible for how this software is used.

## Author

**Vortex**
