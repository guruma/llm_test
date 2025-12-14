#!/usr/bin/env python3
"""MSDS 16섹션 추출기 - PDF에서 물질안전보건자료 섹션 추출"""

import argparse
import json
import sys
from pathlib import Path

from pdf_reader import extract_text_from_pdf
from msds_parser import parse_msds, MSDS_SECTIONS


def save_sections_as_markdown(result: dict, output_dir: Path):
    """각 섹션을 개별 마크다운 파일로 저장"""
    output_dir.mkdir(parents=True, exist_ok=True)

    for i in range(1, 17):
        section_key = f"section_{i}"
        section_name = MSDS_SECTIONS[section_key]
        content = result.get(section_key, "")

        # 마크다운 파일 생성
        md_content = f"# {i}. {section_name}\n\n{content}\n"
        md_path = output_dir / f"section{i}.md"
        md_path.write_text(md_content, encoding="utf-8")

    print(f"결과 저장됨: {output_dir}/section1.md ~ section16.md", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="PDF MSDS에서 16개 섹션을 추출합니다."
    )
    parser.add_argument("pdf_path", help="MSDS PDF 파일 경로")
    parser.add_argument(
        "-m", "--model",
        default="llama3.1:8b",
        help="Ollama 모델 (기본: llama3.1:8b)"
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="results",
        help="결과를 저장할 디렉토리 (기본: results)"
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="PDF에서 추출한 원본 텍스트만 출력"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="JSON 형식으로 화면에 출력 (파일 저장 안함)"
    )

    args = parser.parse_args()

    # PDF 파일 존재 확인
    pdf_path = Path(args.pdf_path)
    if not pdf_path.exists():
        print(f"오류: 파일을 찾을 수 없습니다: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    # PDF 텍스트 추출
    print(f"PDF 읽는 중: {pdf_path}", file=sys.stderr)
    text = extract_text_from_pdf(str(pdf_path))

    if not text.strip():
        print("오류: PDF에서 텍스트를 추출할 수 없습니다.", file=sys.stderr)
        print("이미지 기반 PDF일 수 있습니다. OCR이 필요합니다.", file=sys.stderr)
        sys.exit(1)

    # 원본 텍스트만 출력
    if args.raw:
        print(text)
        return

    # LLM으로 섹션 파싱
    print(f"MSDS 분석 중 (모델: {args.model})...", file=sys.stderr)
    result = parse_msds(text, model=args.model)

    # 결과 출력
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        # results/<pdf_name>/section1.md ~ section16.md 형식으로 저장
        pdf_name = pdf_path.stem  # 확장자 제외한 파일명
        output_dir = Path(args.output_dir) / pdf_name
        save_sections_as_markdown(result, output_dir)


if __name__ == "__main__":
    main()
