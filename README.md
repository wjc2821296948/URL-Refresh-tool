# URL-Refresh-tool


# 🌐 **多线程代理访问模拟器** (Threaded Proxy Request Simulator)

这是一个简单而高效的 Python 脚本项目，旨在模拟通过 HTTP 或 SOCKS5 代理进行的多线程请求。它支持并发访问目标 URL，适用于数据抓取、绕过 IP 限制等场景。通过使用代理与随机化 `User-Agent`，你可以模拟更真实的用户行为，并且可以轻松配置代理、线程数和访问次数等参数。

### 🛠 **项目文件**

* `refresh.py`：不使用代理的普通版本，适合不需要代理的访问场景。
* `refresh-proxy.py`：使用本地代理（`127.0.0.1:30001`）的版本，适合需要通过代理进行访问的场景（支持 HTTP 和 SOCKS5）。

### ⚙ **特性**

* **多线程支持**：使用线程池（ThreadPoolExecutor）并发执行请求，提高请求效率。
* **代理支持**：可以选择 HTTP 或 SOCKS5 代理，支持自定义代理地址（如 `127.0.0.1:30001`）。
* **随机化行为**：从 `User-Agent` 文件和 `URL` 文件中随机选择，模拟真实访问行为。
* **异常处理与重试**：捕获并报告失败的请求，支持继续执行后续任务。
* **灵活配置**：支持修改线程数、访问次数、代理类型等参数，灵活适应不同场景。

### 🛠 **安装依赖**

1. 克隆仓库到本地：

   ```bash
   git clone https://github.com/yourusername/repository-name.git
   cd repository-name
   ```

2. 安装所需依赖：

   ```bash
   pip install -r requirements.txt
   ```

   如果使用 SOCKS5 代理，额外安装 SOCKS 相关依赖：

   ```bash
   pip install requests[socks]
   ```

### 📂 **项目文件说明**

#### 1. **`refresh.py`** - **不使用代理的版本**

* 该版本模拟访问目标网站时不使用代理，直接通过本地 IP 进行请求。
* 适用于普通访问场景，其中不涉及代理 IP 或绕过防火墙的需求。
* 在执行过程中会随机选择 `User-Agent` 和目标 URL，并且每次请求之间随机停留 1~5 秒，模拟真人行为。

**使用方法**：

* 在 `User-Agent.txt` 和 `url.txt` 中分别添加多个 `User-Agent` 和目标 URL，每个条目一行。
* 运行脚本：

  ```bash
  python refresh.py
  ```
* 输入模拟访问次数和使用的线程数。

#### 2. **`refresh-proxy.py`** - **使用本地代理（`127.0.0.1:30001`）的版本**

* 该版本在模拟访问时通过本地 HTTP 或 SOCKS5 代理进行请求，适用于需要代理访问的场景。
* 你可以配置代理类型（HTTP 或 SOCKS5），并设置代理地址（默认为 `127.0.0.1:30001`）。
* 该版本同样支持多线程，并对每个线程的请求行为进行随机化。

**使用方法**：

* 如果你使用的是 SOCKS5 代理，需要安装 `requests[socks]`：

  ```bash
  pip install requests[socks]
  ```
* 在 `User-Agent.txt` 和 `url.txt` 中分别添加多个 `User-Agent` 和目标 URL，每个条目一行。
* 运行脚本：

  ```bash
  python refresh-proxy.py
  ```
* 输入模拟访问次数和使用的线程数。

### 🚀 **如何使用**

1. 克隆仓库：

   ```bash
   git clone https://github.com/yourusername/repository-name.git
   cd repository-name
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

3. 配置文件：

   * 在 `User-Agent.txt` 中添加多个 `User-Agent`，每个一行。
   * 在 `url.txt` 中添加多个目标 URL，确保每个 URL 独占一行。

4. 选择你要运行的脚本：

   * 不使用代理（普通访问）：运行 `python refresh.py`
   * 使用本地代理：运行 `python refresh-proxy.py`

5. 输入模拟访问次数和线程数（建议 5~20 线程）。

### 🌍 **应用场景**

* **数据抓取**：快速访问多个目标 URL，抓取数据。
* **绕过简单防火墙**：通过随机 User-Agent 和代理 IP 模拟不同用户访问，避免被 IP 限制。
* **负载测试**：通过模拟多线程访问，测试目标网站的响应和性能。

### 💡 **注意事项**

* 请确保你有合法权限进行目标网站的访问或数据抓取。
* **避免滥用**：不要用于恶意攻击或过于频繁的请求，遵守目标网站的 `robots.txt` 和相关法律法规。
* 如果目标站点启用了更严格的防护（如 Cloudflare 或 CAPTCHA），可能需要进一步的反制手段。

### ✨ **贡献**

* 欢迎任何贡献！如果你有改进建议或想提交 PR，请随时发起请求。

### 📄 **License**

该项目采用 [MIT License](LICENSE)，详情请查看 LICENSE 文件。

---

希望这份 `README.md` 能帮你更好地展示你的项目。如果你有任何修改或额外需求，可以随时告诉我，我会帮你调整！
