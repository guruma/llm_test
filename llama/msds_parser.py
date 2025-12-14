"""MSDS 16섹션 파싱 모듈 (Ollama/llama 사용) - 섹션별 추출 방식"""

import json
import sys
import ollama


MSDS_SECTIONS = {
    "section_1": "화학제품과 회사에 관한 정보",
    "section_2": "유해성·위험성",
    "section_3": "구성성분의 명칭 및 함유량",
    "section_4": "응급조치 요령",
    "section_5": "폭발·화재시 대처방법",
    "section_6": "누출 사고 시 대처방법",
    "section_7": "취급 및 저장방법",
    "section_8": "노출방지 및 개인보호구",
    "section_9": "물리화학적 특성",
    "section_10": "안정성 및 반응성",
    "section_11": "독성에 관한 정보",
    "section_12": "환경에 미치는 영향",
    "section_13": "폐기시 주의사항",
    "section_14": "운송에 필요한 정보",
    "section_15": "법적 규제 현황",
    "section_16": "그 밖의 참고사항",
}

SYSTEM_PROMPT = """You are an MSDS (Material Safety Data Sheet) data extraction assistant.
Extract the requested section content from Korean MSDS documents.
Return ONLY the extracted content as plain text. No JSON, no explanations."""


def extract_single_section(text: str, section_num: int, model: str) -> str:
    """
    단일 섹션을 추출합니다.

    Args:
        text: MSDS 전체 텍스트
        section_num: 섹션 번호 (1-16)
        model: 사용할 Ollama 모델

    Returns:
        추출된 섹션 내용 (문자열)
    """
    section_key = f"section_{section_num}"
    section_name = MSDS_SECTIONS[section_key]

    prompt = f"""Extract ONLY section {section_num} ({section_name}) from this Korean MSDS document.

Section {section_num}: {section_name}

Instructions:
- Find and extract ALL content belonging to this section
- Return the content as plain text
- If this section is not found in the document, return exactly: NOT_FOUND
- Do NOT include content from other sections

MSDS Document:
{text}

Extracted content for section {section_num} ({section_name}):"""

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0.1, "num_ctx": 16384},
    )

    result = response["message"]["content"].strip()

    # NOT_FOUND 처리
    if result == "NOT_FOUND" or "not found" in result.lower()[:20]:
        return ""

    return result


def parse_msds(text: str, model: str = "llama3.1:8b") -> dict:
    """
    MSDS 텍스트에서 16개 섹션을 개별적으로 추출합니다.

    Args:
        text: MSDS 전체 텍스트
        model: 사용할 Ollama 모델 (기본: llama3.1:8b)

    Returns:
        16개 섹션이 담긴 딕셔너리
    """
    result = {}

    for i in range(1, 17):
        section_name = MSDS_SECTIONS[f"section_{i}"]
        print(f"섹션 {i}/16 추출 중: {section_name}...", file=sys.stderr)

        content = extract_single_section(text, i, model)
        result[f"section_{i}"] = content

    return result


if __name__ == "__main__":
    # 테스트용
    sample_text = """
    1. 화학제품과 회사에 관한 정보
    제품명: 에탄올
    회사명: 테스트화학

    2. 유해성·위험성
    인화성 액체
    """
    result = parse_msds(sample_text)
    print(json.dumps(result, ensure_ascii=False, indent=2))
