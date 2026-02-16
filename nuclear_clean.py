import os
import re

target_dir = 'archive'

def is_printable(char):
    # 只保留正常的文字、数字、标点符号和中文字符
    # 剔除导致 Lua 过滤器崩溃的控制字符和损坏字符
    codepoint = ord(char)
    if codepoint == 0xfffd: # 物理删除那个报错的  字符
        return False
    if codepoint < 32 and char not in '\n\r\t': # 剔除不可见的控制符
        return False
    return True

print("--- 启动核能级清洗：物理抹除所有潜在毒素 ---")

count = 0
for filename in os.listdir(target_dir):
    if filename.endswith('.md'):
        path = os.path.join(target_dir, filename)
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # 1. 过滤掉所有怪异字符
            clean_content = "".join(c for c in content if is_printable(c))
            
            # 2. 规范化 YAML 头部（确保标题被引号包裹，避开特殊字符冲突）
            lines = clean_content.split('\n')
            final_lines = []
            in_yaml = False
            for line in lines:
                if line.strip() == '---':
                    in_yaml = not in_yaml
                    final_lines.append(line)
                    continue
                
                if in_yaml and line.startswith('title:'):
                    # 提取标题并强行加双引号
                    t = line.replace('title:', '').strip().strip('"').strip("'")
                    final_lines.append(f'title: "{t}"')
                elif in_yaml and line.startswith('date:'):
                    d = line.replace('date:', '').strip().strip('"').strip("'")
                    final_lines.append(f'date: "{d}"')
                else:
                    final_lines.append(line)

            # 3. 以最纯净的格式写回
            with open(path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(final_lines))
            count += 1
        except:
            pass

print(f"--- 清洗完毕：{count} 个文件已进入‘无菌状态’ ---")