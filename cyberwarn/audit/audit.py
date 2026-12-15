"""
Module: web-audit
"""
import sys
from cyberwarn.core.core import CoreSetting, divide_line
from cyberwarn.core.colors import RED, RESET, BLUE, GREEN, BOLD, YELLOW
from cyberwarn.fuzz.fuzz_dirs import fuzz_dirs
from cyberwarn.fuzz.get_links import get_links
from cyberwarn.fuzz.get_comments import get_comments
from cyberwarn.fuzz.bad_headers import bad_headers
from cyberwarn.fuzz.get_params import params_finder


def web_audit(args:dict[str]):
    url = args["--url"]
    template = ""
    workers = args["--workers"]

    try:
        workers = int(workers)
    except ValueError:
        sys.exit(f"| {RED}Значение workers должно быть числовым{RESET}")

    settings = CoreSetting().get_web_audit_settings()
    
    wordlist_dirs = settings["wordlist-dirs"]
    wordlist_files = settings["wordlist-files"]
    wordlist_url_params = settings["wordlist-url-params"]
    bad_headers_default = settings["bad-headers-default"]
    bad_headers_payloads = settings["bad-headers-payloads"]

    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}Check dirs...{RESET}"
            )
    fuzz_dirs(
            args={
                "--url":url,
                "--wordlist":wordlist_dirs,
                "--workers":workers,
                "template":template
                }
            )

    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}Check files...{RESET}"
            )
    fuzz_dirs(
            args={
                "--url":url,
                "--wordlist":wordlist_files,
                "--workers":workers,
                "template":template
                }
            )
    
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}Check comments...{RESET}"
            )
    get_comments(
            args={"--url":url, "template":template}
            )
    
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}Check links...{RESET}"
            )
    get_links(
            args={"--url":url, "template":template}
            )
    
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}check bad headers...{RESET}"
            )
    bad_headers(
            args={
                "--url":url,
                "--headers":bad_headers_default,
                "--payloads":bad_headers_payloads,
                "template":template
                }
            )
    
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {GREEN}check url params...{RESET}"
            )
    params_finder(
            args={
                "--url":url,
                "--workers":workers,
                "--wordlist":wordlist_url_params,
                "template":template
                }
            )
