import requests
from bs4 import BeautifulSoup
import os
import re
from urllib.parse import urljoin, urlparse
from pathlib import Path
import json
from datetime import datetime
from typing import List, Dict, Optional

class BatchWebCrawler:
    """
    Web crawler để cạo nội dung và ảnh từ nhiều URLs
    Lưu tất cả ảnh vào một thư mục chung
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        
    def get_page_content(self, url: str) -> Optional[str]:
        """Lấy nội dung HTML từ URL"""
        try:
            response = self.session.get(url, timeout=30)
            response.encoding = response.apparent_encoding
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"❌ Lỗi khi tải {url}: {e}")
            return None
    
    def extract_main_content(self, soup: BeautifulSoup, url: str) -> Dict:
        """Trích xuất nội dung chính từ trang web"""
        content_data = {
            'title': '',
            'description': '',
            'content': '',
            'images': []
        }
        
        # Lấy title
        title_tag = soup.find('h1') or soup.find('title')
        if title_tag:
            content_data['title'] = title_tag.get_text(strip=True)
        
        # Lấy description
        meta_desc = soup.find('meta', {'name': 'description'}) or \
                    soup.find('meta', {'property': 'og:description'})
        if meta_desc:
            content_data['description'] = meta_desc.get('content', '')
        
        # Các selector cho các trang tin tức Việt Nam
        content_selectors = [
            {'class': 'article-content'},
            {'class': 'detail-content'},
            {'class': 'article-body'},
            {'class': 'content-detail'},
            {'class': 'detail-content-body'},
            {'class': 'article__body'},
            {'class': 'content'},
            {'itemprop': 'articleBody'},
            {'id': 'article-body'},
            {'class': re.compile(r'content|article|detail', re.I)}
        ]
        
        main_content = None
        for selector in content_selectors:
            main_content = soup.find('div', selector)
            if main_content:
                break
        
        # Phương án dự phòng: tìm div có nhiều đoạn văn nhất
        if not main_content:
            all_divs = soup.find_all('div')
            max_p_count = 0
            for div in all_divs:
                p_count = len(div.find_all('p'))
                if p_count > max_p_count:
                    max_p_count = p_count
                    main_content = div
        
        if main_content:
            # Trích xuất text
            paragraphs = main_content.find_all(['p', 'h2', 'h3', 'h4'])
            content_text = []
            for p in paragraphs:
                text = p.get_text(strip=True)
                if text and len(text) > 10:
                    content_text.append(text)
            content_data['content'] = '\n\n'.join(content_text)
            
            # Trích xuất images
            images = main_content.find_all('img')
            for img in images:
                img_url = (img.get('data-src') or 
                          img.get('data-lazy-src') or 
                          img.get('data-original') or 
                          img.get('data-srcset') or
                          img.get('data-lazyload') or
                          img.get('data-lazysrc') or
                          img.get('src'))
                
                if img_url and not img_url.startswith('data:'):
                    # Xử lý srcset
                    if ',' in str(img_url):
                        img_url = img_url.split(',')[0].split()[0]
                    
                    # Chuyển đổi URL tương đối thành tuyệt đối
                    img_url = urljoin(url, img_url)
                    img_alt = img.get('alt', '')
                    img_caption = ''
                    
                    # Tìm caption
                    parent = img.find_parent(['figure', 'div'])
                    if parent:
                        caption_tag = parent.find(['figcaption', 'p'], 
                                                 class_=re.compile(r'caption|description', re.I))
                        if caption_tag:
                            img_caption = caption_tag.get_text(strip=True)
                    
                    content_data['images'].append({
                        'url': img_url,
                        'alt': img_alt,
                        'caption': img_caption
                    })
        
        return content_data
    
    def download_image(self, img_url: str, save_path: str) -> bool:
        """Download ảnh từ URL và lưu vào đường dẫn chỉ định"""
        try:
            response = self.session.get(img_url, timeout=30, stream=True)
            response.raise_for_status()
            
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            
            return True
        except Exception as e:
            print(f"  ⚠️  Lỗi khi tải ảnh {img_url}: {e}")
            return False
    
    def crawl_urls(self, urls: List[str], output_image_path: str) -> List[Dict]:
        """
        Crawl danh sách URLs và lưu ảnh vào thư mục chung
        
        Args:
            urls: Danh sách các URLs cần crawl
            output_image_path: Đường dẫn thư mục để lưu tất cả ảnh
            
        Returns:
            List các dict chứa thông tin nội dung đã crawl
        """
        # Tạo thư mục lưu ảnh nếu chưa có
        os.makedirs(output_image_path, exist_ok=True)
        
        results = []
        total_images = 0
        image_counter = 1  # Đếm ảnh toàn cục
        
        print(f"\n{'='*70}")
        print(f"🚀 BẮT ĐẦU CRAWL {len(urls)} URLs")
        print(f"📁 Thư mục lưu ảnh: {os.path.abspath(output_image_path)}")
        print(f"{'='*70}\n")
        
        for idx, url in enumerate(urls, 1):
            print(f"[{idx}/{len(urls)}] 🔍 Đang crawl: {url}")
            
            # Lấy nội dung HTML
            html = self.get_page_content(url)
            if not html:
                print(f"  ❌ Không thể lấy nội dung từ URL này\n")
                continue
            
            # Parse HTML
            soup = BeautifulSoup(html, 'html.parser')
            
            # Trích xuất nội dung
            content_data = self.extract_main_content(soup, url)
            
            # Download ảnh
            downloaded_images = []
            if content_data['images']:
                print(f"  📷 Tìm thấy {len(content_data['images'])} ảnh")
                
                for img_data in content_data['images']:
                    # Lấy extension từ URL
                    parsed_url = urlparse(img_data['url'])
                    ext = os.path.splitext(parsed_url.path)[1]
                    if not ext or ext.lower() not in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp']:
                        ext = '.jpg'
                    
                    # Tạo tên file duy nhất
                    filename = f"image_{image_counter:04d}{ext}"
                    filepath = os.path.join(output_image_path, filename)
                    
                    # Download ảnh
                    if self.download_image(img_data['url'], filepath):
                        downloaded_images.append({
                            'filename': filename,
                            'filepath': filepath,
                            'original_url': img_data['url'],
                            'alt': img_data['alt'],
                            'caption': img_data['caption']
                        })
                        image_counter += 1
                        total_images += 1
                
                print(f"  ✅ Đã tải {len(downloaded_images)} ảnh")
            
            # Tạo kết quả cho URL này
            result = {
                'url': url,
                'title': content_data['title'],
                'description': content_data['description'],
                'content': content_data['content'],
                'images': downloaded_images,
                'crawled_at': datetime.now().isoformat()
            }
            
            results.append(result)
            
            print(f"  📄 Tiêu đề: {content_data['title'][:60]}...")
            print(f"  📝 Độ dài nội dung: {len(content_data['content'])} ký tự")
            print()
        
        # In tóm tắt
        print(f"{'='*70}")
        print(f"✅ HOÀN THÀNH!")
        print(f"{'='*70}")
        print(f"📊 Tổng số URLs đã crawl: {len(results)}/{len(urls)}")
        print(f"🖼️  Tổng số ảnh đã tải: {total_images}")
        print(f"📁 Thư mục ảnh: {os.path.abspath(output_image_path)}")
        print(f"{'='*70}\n")
        
        return results


def save_results_to_json(results: List[Dict], output_file: str):
    """
    Lưu kết quả crawl vào file JSON
    
    Args:
        results: List kết quả từ crawler
        output_file: Đường dẫn file JSON output
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"💾 Đã lưu kết quả vào: {output_file}")


def save_results_to_text(results: List[Dict], output_file: str):
    """
    Lưu kết quả crawl vào file text dễ đọc
    
    Args:
        results: List kết quả từ crawler
        output_file: Đường dẫn file text output
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"KẾT QUẢ CRAWL - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"{'='*70}\n\n")
        
        for idx, result in enumerate(results, 1):
            f.write(f"[{idx}] {result['title']}\n")
            f.write(f"URL: {result['url']}\n")
            f.write(f"Mô tả: {result['description']}\n")
            f.write(f"Số ảnh: {len(result['images'])}\n")
            f.write(f"\nNỘI DUNG:\n{'-'*70}\n")
            f.write(f"{result['content']}\n")
            f.write(f"\n{'='*70}\n\n")
    
    print(f"💾 Đã lưu kết quả text vào: {output_file}")

