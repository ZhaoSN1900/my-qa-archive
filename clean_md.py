import os

# 设定你存放 500 多个 md 文件的文件夹路径
target_dir = 'archive'

print("--- 开始清洗 Markdown 文件中的非法字符 ---")

count = 0
for filename in os.listdir(target_dir):
    if filename.endswith('.md'):
        file_path = os.path.join(target_dir, filename)
        
        # 1. 以二进制读取，再用 utf-8 解码，忽略无法识别的错误字符
        try:
            with open(file_path, 'rb') as f:
                raw_data = f.read()
            
            # 核心步骤：通过 ignore 彻底剔除那些导致报错的乱码字符
            clean_content = raw_data.decode('utf-8', errors='ignore')
            
            # 2. 重新写回文件
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(clean_content)
            
            count += 1
        except Exception as e:
            print(f"处理 {filename} 时出错: {e}")

print(f"--- 清洗完成！共处理 {count} 个文件 ---")
print("现在请重新尝试运行: quarto preview")