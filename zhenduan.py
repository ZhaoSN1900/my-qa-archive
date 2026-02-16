file_path = r'archive\test_01.md' # 请确保路径和文件名准确

try:
    with open(file_path, 'rb') as f:
        raw = f.read(10)
        print(f"文件前10个字节的十六进制: {raw.hex(' ')}")
        
    if raw.startswith(b'\xef\xbb\xbf'):
        print("发现刺客：这个文件带了 BOM 头！Quarto 极其讨厌它。")
    elif not raw.startswith(b'---'):
        print("发现异常：文件开头不是标准的 ---，可能存在不可见字符。")
    else:
        print("奇怪：开头看起来很正常。")
except Exception as e:
    print(f"无法读取文件: {e}")