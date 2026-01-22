#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract text content from PPTX files and save as Markdown.
This script extracts slide-by-slide content for presentation script generation.
"""

import os
import sys
from pptx import Presentation


def extract_ppt_to_md(pptx_path, output_path):
    """
    Extract text content from PPTX file and save as Markdown.

    Args:
        pptx_path (str): Path to PPTX file
        output_path (str): Path for output MD file

    Returns:
        str: Absolute path to the generated MD file
    """
    if not os.path.exists(pptx_path):
        print(f"错误：找不到PPTX文件：{pptx_path}")
        sys.exit(1)

    print(f"正在提取PPT内容：{pptx_path}")

    # Load presentation
    prs = Presentation(pptx_path)

    # Extract content
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# PPT内容提取\n\n")
        f.write(f"源文件: {os.path.basename(pptx_path)}\n")
        f.write(f"总页数: {len(prs.slides)}\n\n")
        f.write("---\n\n")

        for i, slide in enumerate(prs.slides):
            f.write(f"## 第 {i + 1} 页\n\n")

            # Extract text from all shapes
            texts = []
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    texts.append(shape.text.strip())

            if texts:
                f.write("\n".join(texts) + "\n\n")
            else:
                f.write("*（此页无文字内容）*\n\n")

            f.write("---\n\n")

    output_abs_path = os.path.abspath(output_path)
    print(f"✅ 内容提取完成：{output_abs_path}")
    return output_abs_path


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("用法: python extract_ppt_content.py <pptx文件路径> <输出md文件路径>")
        sys.exit(1)

    pptx_file = sys.argv[1]
    output_file = sys.argv[2]

    extract_ppt_to_md(pptx_file, output_file)
