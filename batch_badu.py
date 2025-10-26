import requests
from bs4 import BeautifulSoup
import json
import time
import random

def get_baidu_hot_list():
    url = "https://top.baidu.com/board?tab=realtime"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        hot_items = soup.select('div.category-wrap_iQLoo')
        
        hot_list = []
        for i, item in enumerate(hot_items[:10], 1):
            # 标题
            title_elem = item.select_one('div.c-single-text-ellipsis')
            title = title_elem.get_text(strip=True) if title_elem else f"未知标题 #{i}"
            
            # 链接
            link_elem = item.select_one('a')
            link = link_elem['href'] if (link_elem and 'href' in link_elem.attrs) else "#"
            
            # 热度值（可能是数字或"爆"等标签）
            hot_elem = item.select_one('div.hot-index_1Bl1a')
            hot_value = hot_elem.get_text(strip=True) if hot_elem else "未知热度"
            
            # 摘要
            desc_elem = item.select_one('div.desc_3CTjT')
            description = desc_elem.get_text(strip=True) if desc_elem else "暂无摘要"
            
            # 来源
            source_elem = item.select_one('div.source_1F3La')
            source = source_elem.get_text(strip=True) if source_elem else "未知来源"
            
            # 分类标签
            tag_elem = item.select_one('div.tag_22RKB')
            tag = tag_elem.get_text(strip=True) if tag_elem else "热点"
            
            hot_list.append({
                "rank": i,
                "title": title,
                "link": link,
                "hot_value": hot_value,
                "description": description,
                "source": source,
                "tag": tag
            })
        
        # 保存数据
        with open('baidu_hot_list.json', 'w', encoding='utf-8') as f:
            json.dump(hot_list, f, ensure_ascii=False, indent=2)
        
        return hot_list
    
    except Exception as e:
        print(f"获取失败: {e}")
        return None

if __name__ == "__main__":
    print("正在获取百度热榜数据...")
    hot_list = get_baidu_hot_list()
    if hot_list:
        print("数据已更新至 baidu_hot_list.json")
    time.sleep(random.uniform(1, 2))