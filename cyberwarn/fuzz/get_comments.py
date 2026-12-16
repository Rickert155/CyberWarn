"""
Модуль: get html comments 
"""
import requests
import sys
from bs4 import BeautifulSoup
from cyberwarn.core.header import Headers
from cyberwarn.core.core import get_proxy
from cyberwarn.core.colors import RED, RESET, BLUE, GREEN, BOLD, YELLOW

def recording_comments(url:str, comments:list=None):
    file_name = url.split("://")[1].replace("/", "--")+".comments.txt"
    with open(file_name, "w") as file:
        text_comment = ""
        for comment in comments:
            text_comment+=f"{comment}\n"
        text_comment.strip()
        file.write(text_comment)

def get_comments(args:dict[str]):
    url = args["--url"]
    template = args["template"]
    if not url.startswith("https://") and not url.startswith("http://"):
        sys.exit(f"| {RED}Пример использования: {template}{RESET}")

    if url[-1] == "/":url = url[:-1]
    try:
        headers = Headers().create_headers()
        proxy = get_proxy()
        response = requests.get(url, headers=headers, proxies=proxy)
        if response.status_code == 200:
            list_lines = []
            source_text = response.text
            text_lines = source_text.split("\n")
            for line in text_lines:
                line = line.strip()
                if "<!--" in line:
                    list_lines.append(line)
                if "//" in line and "http" not in line:
                    list_lines.append(line)
                if line.startswith("*"):
                    if len(line.replace("*", "").strip()) != 0:
                        list_lines.append(line)

            recording_comments(url=url, comments=list_lines)
            count_line = 0 
            for line in list_lines:
                count_line+=1
                print(f"| [{count_line}] {line}")
        else:
            print(f"| {RED}Status code: {response.status_code} {url}{BOLD}")
            return False
    except Exception as err:
        print(f"| {RED}{err}{RESET}")
