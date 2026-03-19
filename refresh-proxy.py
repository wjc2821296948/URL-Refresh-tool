import requests
import codecs
from tqdm import tqdm
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


# ===== 配置区 =====
PROXY_TYPE = "http"   # 可选: http / socks5
PROXY_ADDR = "127.0.0.1:30001"


def get_proxies():
    if PROXY_TYPE == "http":
        return {
            "http": f"http://{PROXY_ADDR}",
            "https": f"http://{PROXY_ADDR}"
        }
    elif PROXY_TYPE == "socks5":
        return {
            "http": f"socks5h://{PROXY_ADDR}",
            "https": f"socks5h://{PROXY_ADDR}"
        }


def head():
    with codecs.open("User-Agent.txt", "r", encoding="utf-8") as f:
        head = f.readlines()
    return {"User-Agent": random.choice(head).strip()}


def getURL():
    with codecs.open("url.txt", "r", encoding="utf-8") as f:
        URL = f.readlines()
    return random.choice(URL).strip()


def askURL(task_id):
    header = head()
    url = getURL()
    proxies = get_proxies()

    try:
        response = requests.get(
            url=url,
            headers=header,
            proxies=proxies,
            timeout=10
        )
        print(f"[{task_id}] 状态码:", response.status_code)
    except Exception as e:
        print(f"[{task_id}] 访问失败:", e)

    time.sleep(random.uniform(1, 5))


def main():
    total = int(input("请输入模拟访问次数："))
    thread_num = int(input("请输入线程数（建议 5~20）："))

    with ThreadPoolExecutor(max_workers=thread_num) as executor:
        futures = [executor.submit(askURL, i + 1) for i in range(total)]

        for _ in tqdm(as_completed(futures), total=total, desc="正在访问", ncols=70):
            pass


if __name__ == '__main__':
    main()