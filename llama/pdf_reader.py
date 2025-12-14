"""PDF 텍스트 추출 모듈"""

import fitz  # pymupdf


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    PDF 파일에서 텍스트를 추출합니다.

    Args:
        pdf_path: PDF 파일 경로

    Returns:
        추출된 전체 텍스트
    """
    doc = fitz.open(pdf_path)
    text_parts = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        text_parts.append(text)

    doc.close()
    return "\n".join(text_parts)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python pdf_reader.py <pdf_path>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    text = extract_text_from_pdf(pdf_path)
    print(text)
