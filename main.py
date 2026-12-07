
from datetime import datetime
from pathlib import Path


def generate_blog_draft(keyword: str) -> str:
    """Create a basic Markdown blog draft."""

    today = datetime.now().strftime("%Y-%m-%d")

    content = f"""# {keyword}

> AI-assisted blog draft

## Introduction

This article explores {keyword}.

## Main Content

### 1. Overview

Add useful information about {keyword}.

### 2. Key Points

- Important point 1
- Important point 2
- Important point 3

### 3. Practical Tips

Add practical examples and useful advice.

## Conclusion

Summarize the key takeaways.

---
Draft created: {today}
"""

    return content


def main():
    keyword = input("Enter your blog keyword: ").strip()

    if not keyword:
        print("Please enter a keyword.")
        return

    draft = generate_blog_draft(keyword)

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "blog_draft.md"
    output_file.write_text(draft, encoding="utf-8")

    print(f"Blog draft created: {output_file}")


if __name__ == "__main__":
    main()
