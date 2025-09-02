import os
import re
from bs4 import BeautifulSoup
from pathlib import Path


def parse_html_file(file_path):
    """解析HTML文件，提取标题和图片信息"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        soup = BeautifulSoup(content, "html.parser")

        # 提取标题 (<!-- Title 1 --> 后面的h1标签)
        title = ""
        title_comment = soup.find(string=lambda text: text and "Title 1" in text)
        if title_comment:
            # 找到注释后的第一个h1标签
            h1_tag = title_comment.find_next("h1")
            if h1_tag:
                title = h1_tag.get_text(strip=True)

        # 提取图片 (<!-- Image below Title 1 --> 后面的img标签)
        image_url = ""
        image_comment = soup.find(
            string=lambda text: text and "Image below Title 1" in text
        )
        if image_comment:
            # 找到注释后的第一个img标签
            img_tag = image_comment.find_next("img")
            if img_tag:
                image_url = img_tag.get("src", "")

        return {
            "title": title,
            "image": image_url,
            "filename": os.path.basename(file_path),
        }
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
        return None


def scan_examples_folder(examples_dir="examples"):
    """扫描examples文件夹，解析所有HTML文件"""
    examples = []

    if not os.path.exists(examples_dir):
        print(f"Examples directory {examples_dir} not found")
        return examples

    for file_path in Path(examples_dir).glob("*.html"):
        if file_path.is_file():
            result = parse_html_file(file_path)
            if result:
                examples.append(result)

    return examples


def generate_examples_json(examples_dir="examples", output_file="examples_data.json"):
    """生成examples数据的JSON文件"""
    import json

    examples = scan_examples_folder(examples_dir)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(examples, f, ensure_ascii=False, indent=2)

    print(f"Generated {output_file} with {len(examples)} examples")
    return examples


if __name__ == "__main__":
    # 测试解析
    examples = scan_examples_folder()
    for example in examples:
        print(f"Title: {example['title']}")
        print(f"Image: {example['image']}")
        print(f"File: {example['filename']}")
        print("-" * 50)

    # 生成JSON文件
    generate_examples_json()
