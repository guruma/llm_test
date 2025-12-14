# MSDS 16섹션 추출기

PDF 형식의 MSDS(물질안전보건자료)에서 GHS 기준 16개 섹션을 추출하는 도구입니다.

## 요구사항

- Python 3.10+
- Ollama 설치 및 실행
- llama3.1:8b 모델

## 설치

```bash
# 1. Ollama 설치 (macOS)
brew install ollama

# 2. Ollama 서비스 시작
brew services start ollama

# 3. llama 모델 다운로드
ollama pull llama3.1:8b

# 4. Python 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate

# 5. 의존성 설치
pip install -r requirements.txt
```

## 사용법

```bash
# 가상환경 활성화
source venv/bin/activate

# 기본 사용 (results/<pdf명>/ 에 section1.md ~ section16.md 저장)
python main.py <PDF파일경로>

# 출력 디렉토리 지정
python main.py <PDF파일경로> -o output_dir

# JSON으로 화면 출력
python main.py <PDF파일경로> --json

# PDF 원본 텍스트만 출력
python main.py <PDF파일경로> --raw

# 다른 모델 사용
python main.py <PDF파일경로> -m llama3.2
```

## 예시

```bash
python main.py ../msds/KBASF_19071.pdf
```

결과:
```
results/KBASF_19071/
├── section1.md   # 화학제품과 회사에 관한 정보
├── section2.md   # 유해성·위험성
├── section3.md   # 구성성분의 명칭 및 함유량
├── ...
└── section16.md  # 그 밖의 참고사항
```

## 16개 섹션

1. 화학제품과 회사에 관한 정보
2. 유해성·위험성
3. 구성성분의 명칭 및 함유량
4. 응급조치 요령
5. 폭발·화재시 대처방법
6. 누출 사고 시 대처방법
7. 취급 및 저장방법
8. 노출방지 및 개인보호구
9. 물리화학적 특성
10. 안정성 및 반응성
11. 독성에 관한 정보
12. 환경에 미치는 영향
13. 폐기시 주의사항
14. 운송에 필요한 정보
15. 법적 규제 현황
16. 그 밖의 참고사항
