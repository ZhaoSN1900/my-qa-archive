import os
import re

target_dir = 'archive'

# 匹配 2024.05.24 或 2024.5.24
dot_date_pattern = re.compile(r'(\d{4})\.(\d{1,2})\.(\d{1,2})')
# 匹配 2023-2024
range_pattern = re.compile(r'2023-2024')

print("--- 启动：安全版日期修复（跳过正常文件） ---")

processed = 0
skipped_normal = 0
not_found = 0

for filename in os.listdir(target_dir):
    if filename.endswith('.md'):
        path = os.path.join(target_dir, filename)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # 【核心保险】：如果日期不是 2026-01-01，直接跳过，不浪费性能
        if 'date: "2026-01-01"' not in content and 'date: 2026-01-01' not in content:
            skipped_normal += 1
            continue

        real_date = None
        # 寻找正文中的日期
        dot_match = dot_date_pattern.search(content)
        if dot_match:
            year, month, day = dot_match.groups()
            real_date = f"{year}-{int(month):02d}-{int(day):02d}"
        elif range_pattern.search(content):
            real_date = "2024-01-01"

        if real_date:
            # 执行精准替换
            new_content = re.sub(r'date:\s*"2026-01-01"', f'date: "{real_date}"', content)
            if new_content == content:
                new_content = re.sub(r'date:\s*2026-01-01', f'date: "{real_date}"', content)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            processed += 1
        else:
            not_found += 1

print("-" * 30)
print(f"处理完成！")
print(f"✅ 修复了错误日期: {processed} 个")
print(f"🛡️ 保护了正常文件: {skipped_normal} 个 (未做改动)")
print(f"❓ 未能识别日期的异常文件: {not_found} 个")