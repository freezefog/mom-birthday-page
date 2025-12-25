import requests
import json

class BrowserRequestGuide:
    """基于浏览器网络请求的构造指南"""

    def __init__(self):
        self.session = requests.Session()

    def analyze_network_request(self):
        """分析图片中的网络请求信息"""
        print("=" * 60)
        print("浏览器网络请求分析指南")
        print("=" * 60)

        # 基于图片中的信息
        print("从图片中提取的关键信息:")
        print("-" * 40)
        print("请求URL: https://music.163.com/weapi/v1/play/record?csrf_token=1d7425fa9a492343c7e15a371c3a2976")
        print("请求方法: POST")
        print("内容类型: application/json;charset=UTF-8")
        print()

        print("完整的请求构造步骤:")
        print("-" * 40)

        # 步骤1: 获取Cookie
        print("步骤1: 获取有效的Cookie")
        print("  在Edge浏览器中:")
        print("  1. 访问 https://music.163.com")
        print("  2. 登录您的账号")
        print("  3. 按F12 -> Application -> Cookies")
        print("  4. 复制 MUSIC_U, __csrf, 和其他相关cookie")
        print()

        # 步骤2: 获取最新参数
        print("步骤2: 获取最新的请求参数")
        print("  1. 访问用户页面: https://music.163.com/#/user/home?id=568292887")
        print("  2. 按F12 -> Network -> 刷新页面")
        print("  3. 查找包含'record'的XHR请求")
        print("  4. 点击请求 -> Headers标签")
        print("  5. 复制完整的请求头和数据")
        print()

        # 步骤3: 构造请求
        print("步骤3: 构造Python请求")

        example_code = '''
# 示例代码（使用真实的浏览器数据）
import requests
import json

# 从浏览器复制的cookie
cookies = {
    'MUSIC_U': '您的MUSIC_U值',
    '__csrf': '您的__csrf值',
    # 其他需要的cookie
}

# 从浏览器复制的headers
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36...',
    'Referer': 'https://music.163.com/',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Origin': 'https://music.163.com'
}

# 从浏览器复制的请求参数
params_data = {
    'params': '从浏览器复制的params值',
    'encSecKey': '从浏览器复制的encSecKey值'
}

# 构造请求
url = "https://music.163.com/weapi/v1/play/record?csrf_token=从浏览器复制的token"

response = requests.post(url, 
                        data=params_data, 
                        headers=headers, 
                        cookies=cookies)

if response.status_code == 200:
    data = response.json()
    print("请求成功!")
    print(json.dumps(data, ensure_ascii=False, indent=2))
else:
    print(f"请求失败: {response.status_code}")
'''

        print(example_code)

    def practical_extraction_method(self):
        """实际提取方法"""
        print("\n实际参数提取方法:")
        print("-" * 40)

        print("1. 在浏览器开发者工具中:")
        print("   - 找到正确的XHR请求")
        print("   - 点击'Copy' -> 'Copy as cURL'")
        print("   - 将cURL命令转换为Python代码")
        print()

        print("2. 使用在线转换工具:")
        print("   - 将cURL命令粘贴到 curlconverter.com")
        print("   - 自动生成Python代码")
        print()

        print("3. 手动提取关键信息:")
        print("   Headers中需要:")
        print("   - User-Agent")
        print("   - Referer")
        print("   - Content-Type")
        print("   - Cookie (包含MUSIC_U, __csrf)")
        print()
        print("   Form Data中需要:")
        print("   - params (加密参数)")
        print("   - encSecKey (加密密钥)")
        print("   - csrf_token (URL参数)")

    def create_simple_example(self):
        """创建简化的示例"""
        print("\n简化示例（使用模拟数据）:")
        print("-" * 40)

        simple_code = '''
# 简化的请求示例（需要替换为真实数据）
import requests

# 基本配置
url = "https://music.163.com/weapi/v1/play/record"
csrf_token = "从浏览器获取的最新token"  # 需要实时获取

# 请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Referer': 'https://music.163.com/',
    'Content-Type': 'application/x-www-form-urlencoded'
}

# Cookie（需要登录后获取）
cookies = {
    'MUSIC_U': '您的登录token',
    '__csrf': '您的csrf token'
}

# 加密参数（需要从浏览器实时复制）
data = {
    'params': '实时加密参数',
    'encSecKey': '实时加密密钥'
}

# 发送请求
full_url = f"{url}?csrf_token={csrf_token}"
response = requests.post(full_url, data=data, headers=headers, cookies=cookies)

print(f"状态码: {response.status_code}")
if response.status_code == 200:
    print("请求成功!")
    # 处理响应数据
    print(response.json())
'''

        print(simple_code)

    def troubleshooting(self):
        """故障排除指南"""
        print("\n常见问题及解决方案:")
        print("-" * 40)

        print("问题1: 403 Forbidden 或 401 Unauthorized")
        print("  原因: Cookie过期或无效")
        print("  解决: 重新登录并获取新的Cookie")
        print()

        print("问题2: 加密参数错误")
        print("  原因: params/encSecKey已过期")
        print("  解决: 从浏览器复制最新的参数")
        print()

        print("问题3: CSRF token无效")
        print("  原因: token已过期")
        print("  解决: 获取页面中新的csrf_token")
        print()

        print("问题4: 响应数据无法解析")
        print("  原因: 加密响应需要解密")
        print("  解决: 使用网易云官方的解密方法")

def main():
    guide = BrowserRequestGuide()
    guide.analyze_network_request()
    guide.practical_extraction_method()
    guide.create_simple_example()
    guide.troubleshooting()

    print("\n" + "=" * 60)
    print("立即操作:")
    print("1. 在Edge浏览器中打开开发者工具")
    print("2. 按照上述步骤获取真实参数")
    print("3. 将参数填入示例代码中")
    print("4. 运行代码获取真实数据")
    print("=" * 60)

if __name__ == "__main__":
    main()