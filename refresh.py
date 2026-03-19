import requests
import codecs
from tqdm import tqdm
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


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

    try:
        response = requests.get(url=url, headers=header, timeout=10)
        print(f"[{task_id}] 状态码:", response.status_code)
    except Exception as e:
        print(f"[{task_id}] 访问失败:", e)

    # 随机延迟（模拟真实用户）
    time.sleep(random.uniform(1, 5))


def main():
    total = int(input("请输入模拟访问次数："))
    thread_num = int(input("请输入线程数（建议 5~20）："))

    with ThreadPoolExecutor(max_workers=thread_num) as executor:
        futures = [executor.submit(askURL, i+1) for i in range(total)]

        for _ in tqdm(as_completed(futures), total=total, desc="正在访问", ncols=70):
            pass


if __name__ == '__main__':
    main()