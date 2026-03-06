from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_poster(quote, author, output_path="poster.png"):
    # 尺寸与颜色配置
    width, height = 800, 1000
    bg_color = "#1a1a1a"
    text_color = "#ffffff"
    highlight_color = "#ccff00"
    
    # 创建空白图片
    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    try:
        # 这里需要替换为你系统里的中文字体路径
        # 例如 macOS: "/System/Library/Fonts/PingFang.ttc"
        # Windows: "C:/Windows/Fonts/msyh.ttc"
        font_main = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 60)
        font_sub = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 30)
    except:
        # 默认字体（可能不支持中文）
        font_main = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    # 绘制引用符号（装饰）
    try:
        font_quote = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", 200)
    except:
        font_quote = ImageFont.load_default()
    draw.text((60, 20), "“", font=font_quote, fill=(255, 255, 255, 30))

    # 文本处理换行
    lines = textwrap.wrap(quote, width=15)
    
    # 绘制主文本
    y_text = 300
    for line in lines:
        # 简单演示高亮逻辑：如果行包含特定词，这里只是简单全白，实际应用中可以拆分词语
        draw.text((80, y_text), line, font=font_main, fill=text_color)
        y_text += 80

    # 绘制作者
    draw.line([(80, height - 150), (width - 80, height - 150)], fill="#333333", width=2)
    draw.text((80, height - 100), f"@ {author}", font=font_sub, fill="#cccccc")

    # 保存
    img.save(output_path)
    print(f"Poster saved to {output_path}")

if __name__ == "__main__":
    create_poster("在这个时代，你还在考虑钱就落后了", "周鸿祎")
