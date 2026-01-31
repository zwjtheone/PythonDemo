import requests
import json

def get_juejin_article(article_id):
    """通过掘金 GraphQL API 获取文章"""
    
    graphql_url = "https://api.juejin.cn/graph/graphql"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Referer': 'https://juejin.cn/',
    }
    
    # GraphQL 查询
    query = '''
    query ArticleDetail($id: ID!) {
        article(id: $id) {
            articleId
            title
            viewCount
            collectCount
            diggCount
            commentCount
            ctime
            content
            brief
            author {
                userId
                userName
                avatar
            }
            tags {
                tagId
                tagName
            }
        }
    }
    '''
    
    variables = {"id": article_id}
    
    payload = {
        "query": query,
        "variables": variables
    }
    
    print(f"正在获取文章: {article_id}")
    
    try:
        response = requests.post(graphql_url, headers=headers, json=payload, timeout=30)
        
        if response.status_code != 200:
            print(f"请求失败，状态码: {response.status_code}")
            return None
        
        data = response.json()
        
        if 'errors' in data:
            print(f"API 错误: {data['errors']}")
            return None
        
        article = data.get('data', {}).get('article')
        
        if not article:
            print("未找到文章")
            return None
        
        # 格式化时间
        import time
        pub_time = article.get('ctime', 0)
        if pub_time:
            try:
                pub_time = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(int(pub_time)))
            except:
                pub_time = str(pub_time)
        
        result = {
            '标题': article.get('title', '未知标题'),
            '作者': article.get('author', {}).get('userName', '未知作者'),
            '发布时间': pub_time,
            '标签': [tag.get('tagName') for tag in article.get('tags', []) if tag.get('tagName')],
            '阅读量': article.get('viewCount', 0),
            '点赞数': article.get('diggCount', 0),
            '收藏数': article.get('collectCount', 0),
            '评论数': article.get('commentCount', 0),
            '文章内容': article.get('content', ''),
            '简短描述': article.get('brief', ''),
        }
        
        return result
        
    except Exception as e:
        print(f"请求出错: {e}")
        return None

def summarize_article(article):
    """对文章进行总结"""
    if not article:
        return None
    
    title = article.get('标题', '')
    brief = article.get('简短描述', '')
    content = article.get('文章内容', '')
    author = article.get('作者', '')
    tags = article.get('标签', [])
    pub_time = article.get('发布时间', '')
    stats = {
        '阅读': article.get('阅读量', 0),
        '点赞': article.get('点赞数', 0),
        '收藏': article.get('收藏数', 0),
        '评论': article.get('评论数', 0),
    }
    
    # 清理 HTML 标签
    import re
    def clean_html(text):
        if not text:
            return ""
        # 移除 HTML 标签
        clean = re.sub(r'<[^>]+>', '', text)
        # 移除多余空白
        clean = re.sub(r'\s+', ' ', clean).strip()
        return clean
    
    content_clean = clean_html(content)
    
    summary = f"""
📖 文章总结
═══════════════════════════════════════════

📌 标题: {title}
👤 作者: {author}
🏷️ 标签: {', '.join(tags) if tags else '无'}
📅 发布时间: {pub_time}
📊 数据统计: 👁️ 阅读 {stats['阅读']} | 👍 点赞 {stats['点赞']} | ⭐ 收藏 {stats['收藏']} | 💬 评论 {stats['评论']}

📝 文章简介:
{brief}

═══════════════════════════════════════════
📄 文章内容摘要:
{content_clean[:4000] if content_clean else '无内容'}
"""
    
    if len(content_clean) > 4000:
        summary += f"\n\n... (共 {len(content_clean)} 字符，显示前 4000 字)"
    
    summary += "\n═══════════════════════════════════════════"
    
    return summary

def main():
    article_id = "7256879435339628604"
    
    print("\n" + "="*60)
    print("  🔍 掘金文章爬虫 - 正在获取文章内容...")
    print("="*60 + "\n")
    
    article = get_juejin_article(article_id)
    
    if article:
        summary = summarize_article(article)
        print(summary)
        
        # 保存完整内容
        with open('/root/.openclaw/workspace/juejin_article.json', 'w', encoding='utf-8') as f:
            json.dump(article, f, ensure_ascii=False, indent=2)
        print("\n✅ 完整内容已保存到: /root/.openclaw/workspace/juejin_article.json")
    else:
        print("❌ 获取文章失败")

if __name__ == "__main__":
    main()
