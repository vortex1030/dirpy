# DIRPY

<p align="center">
  <img src="assets/banner.png" width="600">
</p>

<h1 align="center">DIRPY</h1>

<p align="center">
  A lightweight directory enumeration tool written in Python.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3-blue)
![Security](https://img.shields.io/badge/Focus-Web%20Security-red)
![Platform](https://img.shields.io/badge/Platform-Linux-lightgrey)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

</p>

---

## About

**DIRPY** is a simple web directory enumeration tool developed in Python.

It performs HTTP GET requests against a target website using a wordlist and identifies possible directories and files based on HTTP response codes.

This project was created for **learning purposes, Python development, and web security studies**.

---

## Features

* Directory and file enumeration.
* HTTP/HTTPS support.
* Web server detection using HTTP headers.
* Wordlist-based scanning.
* HTTP status code analysis.
* Colored terminal output.
* Request timeout protection.
* Error handling.

---

## HTTP Status Detection

| Status Code       | Meaning                         |
| ----------------- | ------------------------------- |
| `200`             | Directory or file found         |
| `301/302/307/308` | Redirect detected               |
| `403/405/501`     | Forbidden or protected resource |
| `404`             | Not found                       |

---

## Requirements

* Python 3.10+

Dependencies:

* requests
* colorama
* python-whois

---

## Installation

Clone the repository:

```bash
git clone https://github.com/vortex1030/DIRPY.git
```

Enter the directory:

```bash
cd DIRPY
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the tool:

```bash
python3 dirpy.py
```
  --option OPTION  Choose the scan type.
  -d D             Site domain, do not use URL.
  -w W             Path to the wordlist.
  -l L             File name.log, type [no] to not create

  Example: python3 --option 1 -d www.domain.com -w wordlist.txt -l example.log     

``

---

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

---

## Project Structure

```
DIRPY/
│
├── main.py
├── requirements.txt
├── README.md
└── assets/
    └── banner.png
```

---

## Technologies

* Python
* Requests
* HTTP Protocol
* Socket Programming
* Pathlib
* Whois

---

## Future Improvements

* [ ] Multithreaded scanning.
* [ ] CLI arguments with argparse.
* [ ] Custom extensions support.
* [ ] Result export.
* [ ] Progress bar.
* [ ] WAF detection.
* [ ] Multiple target scanning.
* [ ] Better wordlist management.

---

## Disclaimer

DIRPY was created for **educational purposes only**.

Do not use this tool against systems without proper authorization.

The user is responsible for how this software is used.

---

## Author

**Vortex**

Developed for learning Python programming and cybersecurity.
