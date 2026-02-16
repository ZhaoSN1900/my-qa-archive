import os
import re

target_dir = 'archive'

print("--- 启动：YAML 标题引号手术级修复 ---")

count = 0
for filename in os.listdir(target_dir):
    if filename.endswith('.md'):
        path = os.path.join(target_dir, filename)
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                raw_content = f.read()

            # 1. 定位 YAML 块
            yaml_match = re.search(r'^---\s*\n(.*?)\n---\s*\n', raw_content, re.DOTALL)
            if not yaml_match:
                continue
                
            yaml_block = yaml_match.group(1)
            remaining_body = raw_content[yaml_match.end():]

            # 2. 提取 title 和 date
            title_match = re.search(r'title:\s*(.*?)(?=\ndate:)', yaml_block, re.DOTALL)
            date_match = re.search(r'date:\s*(.*)', yaml_block)

            if title_match:
                raw_title = title_match.group(1).strip()
                
                # --- 核心修复逻辑 ---
                # 使用正则：删除字符串开头和结尾的所有单引号和双引号（不论有多少个）
                clean_title = re.sub(r'^["\']+|["\']+$', '', raw_title)
                
                # 处理标题内部可能存在的双引号：将其替换为中文双引号 ”
                # 这样既保留了语义，又不会让 YAML 以为字符串提前结束了
                clean_title = clean_title.replace('"', '”').replace("'", "’")
                
                # 再次清理多余换行符，确保标题是一行
                clean_title = clean_title.replace('\n', ' ').replace('\r', '').strip()
                
                # 提取日期
                clean_date = date_match.group(1).strip().strip('"').strip("'") if date_match else "2021-01-01"

                # 3. 重新组装（确保每行只有一对双引号）
                new_yaml = f'---\ntitle: "{clean_title}"\ndate: "{clean_date}"\n---'
                new_content = new_yaml + "\n" + remaining_body

                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                count += 1
        except Exception as e:
            print(f"处理 {filename} 失败: {e}")

print(f"--- 修复完成！已清理 {count} 个文件的嵌套引号 ---")