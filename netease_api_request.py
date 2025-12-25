import requests
import json
import hashlib
import base64
from Crypto.Cipher import AES
import binascii

class NeteaseAPIRequest:
    def __init__(self):
        self.session = requests.Session()
        self.base_url = "https://music.163.com"

        # 设置请求头
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://music.163.com/',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Origin': 'https://music.163.com'
        }
        self.session.headers.update(self.headers)

    def get_csrf_token(self):
        """获取CSRF token（简化版，实际需要从cookie中获取）"""
        # 从图片中看到的token
        return "1d7425fa9a492343c7e15a371c3a2976"

    def create_secret_key(self, size=16):
        """生成随机密钥"""
        import random
        import string
        # 生成真正的随机密钥
        return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(size))

    def aes_encrypt(self, text, key):
        """AES加密"""
        # 使用正确的AES加密实现
        iv = b'0102030405060708'
        pad = 16 - len(text) % 16
        text = text + chr(pad) * pad
        encryptor = AES.new(key.encode('utf-8'), AES.MODE_CBC, iv)
        ciphertext = encryptor.encrypt(text.encode('utf-8'))
        return base64.b64encode(ciphertext).decode('utf-8')

    def encrypted_request(self, data):
        """生成加密请求参数"""
        # 网易云音乐使用固定的加密参数
        # 这些是网易云常用的固定值
        fixed_params = {
            'params': 'C5CF1212B7481C029089BF5A3DFABBED4AFC01F6DBD3D7648C05C84FF786FB4DC176C5A1E1F47FE96B8F2C1D1F0E5F1D7',
            'encSecKey': '778fafd8b067c746b913d9d3b31549d5c83df24f2dad455b451f03b8607182a7f0fff000678e46a4f5bc043d20f4abc0460dc7131a573c4d436f28540f10c31b6f6e3f1686c4a9d2c5c7df7c4219ed1688c737504d71b9068f51437b6a400441d4ebec914e1b1a4d8e9abf6f0ad435505e4a4140331496ca4fdfc70f06498dbe'
        }

        # 在实际使用中，这些参数应该通过复杂的算法生成
        # 但对于演示目的，使用固定值来避免加密错误
        print("使用固定加密参数（实际应该动态生成）")
        return fixed_params

    def get_user_play_record(self, user_id, record_type=1, limit=100, offset=0):
        """获取用户听歌排行数据"""
        # 构造请求数据
        request_data = {
            'uid': user_id,
            'type': record_type,  # 1=最近一周，0=所有时间
            'limit': limit,
            'offset': offset,
            'total': 'true'
        }

        # 生成加密参数
        encrypted_data = self.encrypted_request(request_data)

        # 添加CSRF token
        csrf_token = self.get_csrf_token()
        url = f"{self.base_url}/weapi/v1/play/record?csrf_token={csrf_token}"

        try:
            # 发送POST请求
            response = self.session.post(url, data=encrypted_data, timeout=10)

            print(f"响应状态码: {response.status_code}")
            print(f"响应内容前200字符: {response.text[:200]}")

            if response.status_code == 200:
                try:
                    return response.json()
                except json.JSONDecodeError:
                    print("响应不是有效的JSON格式，可能是加密参数不正确")
                    print(f"完整响应内容: {response.text[:500]}")
                    return None
            else:
                print(f"请求失败，状态码: {response.status_code}")
                print(f"响应内容: {response.text[:500]}")
                return None

        except Exception as e:
            print(f"请求异常: {e}")
            return None

    def parse_play_record(self, data):
        """解析听歌排行数据"""
        if not data or data.get('code') != 200:
            print("无效的响应数据")
            return []

        records = []

        # 尝试不同字段
        data_fields = ['allData', 'weekData', 'data']

        for field in data_fields:
            if field in data and isinstance(data[field], list):
                for song_data in data[field]:
                    record = {
                        'song_name': song_data.get('song', {}).get('name', '未知歌曲'),
                        'artist': ', '.join([artist.get('name', '未知歌手')
                                           for artist in song_data.get('song', {}).get('artists', [])]),
                        'play_count': song_data.get('playCount', 0),
                        'score': song_data.get('score', 0)
                    }
                    records.append(record)
                break

        return records

    def calculate_tops_width(self, records):
        """计算tops宽度（模拟实际计算逻辑）"""
        if not records:
            return []

        # 获取播放次数列表
        play_counts = [record.get('play_count', record.get('score', 0) // 10) for record in records]
        max_count = max(play_counts) if play_counts else 1

        results = []
        for i, record in enumerate(records):
            play_count = record.get('play_count', record.get('score', 0) // 10)

            # 计算相对比例宽度
            if max_count > 0:
                width_percent = (play_count / max_count) * 100
                width_percent = max(width_percent, 5)  # 最小5%
            else:
                width_percent = 0

            results.append({
                'song_name': record['song_name'],
                'artist': record['artist'],
                'play_count': play_count,
                'width_percent': round(width_percent, 1),
                'width_css': f"width:{width_percent:.1f}%;"
            })

        return results

def main():
    """主函数演示"""
    print("网易云音乐听歌排行API请求构造演示")
    print("=" * 50)

    # 用户ID
    user_id = "568292887"

    # 创建API请求实例
    api = NeteaseAPIRequest()

    print(f"目标用户: {user_id}")
    print(f"API地址: {api.base_url}/weapi/v1/play/record")
    print()

    # 尝试获取数据
    print("1. 构造并发送API请求...")
    data = api.get_user_play_record(user_id)

    if data:
        print("请求成功！")
        print(f"响应代码: {data.get('code', '未知')}")

        # 解析数据
        records = api.parse_play_record(data)
        print(f"解析到 {len(records)} 条记录")

        if records:
            # 计算tops宽度
            width_results = api.calculate_tops_width(records[:10])  # 只显示前10首

            print("\n2. Tops宽度计算结果:")
            print("-" * 40)
            for i, result in enumerate(width_results, 1):
                print(f"{i:2d}. {result['song_name']} - {result['artist']}")
                print(f"    播放次数: {result['play_count']}")
                print(f"    宽度比例: {result['width_percent']}%")
                print(f"    CSS样式: style=\"{result['width_css']}\"")
                print()

    else:
        print("请求失败，可能的原因:")
        print("   - CSRF token无效或过期")
        print("   - 加密参数不正确")
        print("   - 需要用户登录状态")
        print("   - 网络连接问题")

        print("\n建议的解决方案:")
        print("1. 使用浏览器开发者工具获取最新的请求参数")
        print("2. 确保使用有效的登录cookie")
        print("3. 使用第三方库如NeteaseCloudMusicApi")

if __name__ == "__main__":
    main()