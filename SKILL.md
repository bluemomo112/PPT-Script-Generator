---
name: ppt-script-generator
description: Generate presentation scripts from PowerPoint files. Use this skill when the user wants to create a presentation script, speaker notes, or oral presentation content from a PPTX file. This skill extracts slide content and generates professional, conversational scripts for each slide with appropriate openings, transitions, and closings.
---
# PPT Script Generator

Generate professional presentation scripts from PowerPoint files with appropriate tone and style.

## Workflow

### Step 1: Clarify Presentation Style

Ask the user about the desired presentation style:

```
请告诉我演讲风格：
1. 学术演讲（严谨、专业、引用数据）
2. 商业演示（简洁、有说服力、关注ROI）
3. 教学讲座（清晰、有互动、循序渐进）
4. 其他（请描述）
```

### Step 2: Extract PPT Content

Run the extraction script to convert PPTX to Markdown:

```bash
python3 scripts/extract_ppt_content.py <pptx_file_path> <output_md_path>
```

**Example:**

```bash
python3 scripts/extract_ppt_content.py input.pptx ppt_content.md
```

The script will:

- Extract text from each slide
- Save as structured Markdown with page numbers
- Print the output file path

**Important:** Use the skill directory as the base path for `scripts/extract_ppt_content.py`.

### Step 3: Read Extracted Content

Read the generated Markdown file to understand the presentation structure and content.

### Step 4: Generate Presentation Script

For each slide in the extracted content:

1. **Analyze slide content**: Understand the main message and key points
2. **Adapt length to content**:
   - Simple slides (title only, minimal text): 1-2 sentences
   - Content-rich slides: Multiple sentences covering all key points
3. **Use conversational yet professional tone**
4. **Include transitions**: Add natural flow between slides
5. **Add opening and closing**:
   - First slide: Engaging opening
   - Last slide: Strong conclusion

**Script Format:**

```markdown
# 演讲稿

## 第 1 页

[开场白 + 第一页内容的口语化演讲稿]

---

## 第 2 页

[承接上一页 + 第二页内容的口语化演讲稿]

---

[继续...]

---

## 第 N 页

[最后一页内容的口语化演讲稿 + 结束语]
```

### Step 5: Save Script

Save the generated script as a new Markdown file:

- Naming convention: `{original_name}_script.md`
- Place in the same directory as the extracted content
- Inform the user of the output location

## Style Guidelines

**Conversational tone:**

- Use natural speech patterns
- Avoid overly formal or written language
- Include rhetorical questions when appropriate

**Professional standards:**

- Maintain expertise in the subject
- Use precise terminology
- Support claims with logic

**Engagement:**

- Direct audience address ("大家可以看到...")
- Emphasize key points ("这里最重要的是...")
- Create momentum between slides

## Example

**Extracted slide content:**

```
## 第 1 页
内容内容内容
```

**Generated script (academic style):**

```
## 第 1 页

各位xxxx，大家好。今天我要和大家分享的主题是xxxx。
我们xxxx。接下来，我将详细介绍这套方案的核心内容。
```

**Generated script (business style):**

```
## 第 1 页

大家好！今天很高兴向各位介绍zxxx。
让我们一起来看看它能为您带来哪些改变。
```

## Resources

### scripts/extract_ppt_content.py

Python script that extracts text content from PPTX files and outputs structured Markdown.

**Usage:** `python3 scripts/extract_ppt_content.py <pptx_path> <output_md_path>`

**Dependencies:** python-pptx (install via `pip install python-pptx`)
