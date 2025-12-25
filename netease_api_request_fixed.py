"""
修复版的网易云音乐API请求工具
使用NeteaseCloudMusic库避免加密问题
"""
from NeteaseCloudMusic import NeteaseCloudMusicApi
import json
import os

class NeteaseAPIRequestFixed:
    def __init__(self):
        self.api = NeteaseCloudMusicApi()

    def get_user_play_record(self, user_id, record_type=1, limit=10):
        """获取用户听歌排行数据 - 修复版本"""
        try:
            print(f"正在获取用户 {user_id} 的听歌记录...")

            # 使用库提供的API获取听歌记录
            response = self.api.request("/user/record", {
                "uid": user_id,
                "type": record_type,  # 1=最近一周，0=所有时间
                "limit": limit
            })

            if response.get('code') == 200:
                print("API请求成功！")
                return response
            else:
                print(f"API请求失败，错误代码: {response.get('code')}")
                print(f"错误信息: {response.get('message', '未知错误')}")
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

        # 网易云API返回的数据结构可能有多种格式
        possible_keys = ['weekData', 'allData', 'data']

        for key in possible_keys:
            if key in data and isinstance(data[key], list) and data[key]:
                song_list = data[key]
                print(f"找到数据键: {key}, 包含 {len(song_list)} 条记录")

                for song_data in song_list:
                    song = song_data.get('song', {})
                    if not song:  # 如果没有song字段，尝试直接解析
                        song = song_data

                    record = {
                        'song_name': song.get('name', '未知歌曲'),
                        'artist': ', '.join([artist.get('name', '未知歌手')
                                           for artist in song.get('ar', song.get('artists', []))]),
                        'play_count': song_data.get('playCount', song_data.get('play_count', 0)),
                        'score': song_data.get('score', 0)
                    }
                    records.append(record)
                break

        if not records:
            print("数据结构解析详情:")
            print(f"可用键: {list(data.keys())}")
            if 'data' in data:
                print(f"data类型: {type(data['data'])}")
                if isinstance(data['data'], dict):
                    print(f"data内容键: {list(data['data'].keys())}")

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
    print("网易云音乐听歌排行API请求演示（修复版）")
    print("=" * 50)

    # 用户ID（可以更换为您想查询的用户ID）
    user_id = "568292887"  # 示例用户ID

    # 创建API请求实例
    api = NeteaseAPIRequestFixed()

    print(f"目标用户: {user_id}")
    print("正在使用NeteaseCloudMusic库，无需复杂加密...")
    print()

    # 尝试获取数据
    print("1. 调用API接口...")
    data = api.get_user_play_record(user_id)

    if data:
        print("请求成功！")
        print(f"响应代码: {data.get('code')}")

        # 解析数据
        records = api.parse_play_record(data)
        print(f"解析到 {len(records)} 条记录")

        if records:
            # 计算tops宽度
            width_results = api.calculate_tops_width(records)

            print("\n2. Tops宽度计算结果:")
            print("-" * 50)
            for i, result in enumerate(width_results, 1):
                print(f"{i:2d}. {result['song_name']}")
                print(f"    艺术家: {result['artist']}")
                print(f"    播放次数: {result['play_count']}")
                print(f"    宽度比例: {result['width_percent']}%")
                print(f"    CSS样式: {result['width_css']}")
                print()

        else:
            print("未解析到有效记录，可能原因:")
            print("   - 用户设置了隐私保护")
            print("   - 用户没有听歌记录")
            print("   - API接口返回数据格式有变化")

            # 展示响应数据的详细结构
            print("\n响应数据结构:")
            print("=" * 30)
            import pprint
            pprint.pprint(data, depth=2)

    else:
        print("请求失败，可能的原因:")
        print("   - 网络连接问题")
        print("   - 用户ID不存在")
        print("   - 需要用户登录权限")

        print("\n建议的解决方案:")
        print("1. 检查网络连接")
        print("2. 使用有效的用户ID")
        print("3. 考虑使用模拟数据进行演示")

def demo_with_mock_data():
    """使用模拟数据演示功能"""
    print("\n使用模拟数据演示:")
    print("=" * 30)

    # 模拟数据
    mock_records = [
        {'song_name': '七里香', 'artist': '周杰伦', 'play_count': 150},
        {'song_name': '晴天', 'artist': '周杰伦', 'play_count': 120},
        {'song_name': '温柔', 'artist': '五月天', 'play_count': 90},
        {'song_name': '倔强', 'artist': '五月天', 'play_count': 80},
        {'song_name': '平凡之路', 'artist': '朴树', 'play_count': 70}
    ]

    api = NeteaseAPIRequestFixed()
    width_results = api.calculate_tops_width(mock_records)

    print("模拟数据结果:")
    print("-" * 40)
    for i, result in enumerate(width_results, 1):
        print(f"{i:2d}. {result['song_name']} - {result['artist']}")
        print(f"    播放次数: {result['play_count']}")
        print(f"    宽度比例: {result['width_percent']}%")
        print()

if __name__ == "__main__":
    # 先尝试真实API调用
    main()

    # 如果真实API调用失败，展示模拟数据
    input("\n按Enter键查看模拟数据演示...")
    demo_with_mock_data()