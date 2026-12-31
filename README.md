# Q8-CA · Quaternionic Cellular Automata

**Open research draft v1.1 · Not peer reviewed · Substantial use of generative AI**

[English paper](Q8-v1.1-EN.pdf) · [한국어 논문](Q8-v1.1-KO.pdf) · [Extra verification](CROSSCHECK.md) · [Citation](CITATION.cff)

Why does the square of the silver ratio appear in a family of 96 quaternionic cellular automata? This project examines a particular class of tie-free rules with an eventual signed shift on every finite ring. The paper presents proposed proofs, a counting formula and an eventual-period bound. See Appendix D for roles and limitations. The author proposed the experimental approach and helped develop QuatLab. ChatGPT performed most of the research and writing, including the mathematical derivations, proof drafts, implementations and translation.

**Try it.** Download the release, extract it and open index.html in a browser. For a first check, use rule Q1-12123146174963-LLL at width 61 with initial seed 1151 and the settings below. The expected least period is 244.

## Cite, reuse and contribute

Please credit **JeongDH**, include the version and link to the release you used. Use the GitHub citation panel for BibTeX or APA. Readers are welcome to cite, test, modify and redistribute materials under the applicable terms below.

- The simulator and verification code (HTML, JavaScript, Python) are offered under the [MIT License](LICENSE). Retain its copyright and permission notices.
- The manuscripts (PDF and TeX), documentation, original tables and logs are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent the contributors hold the relevant rights. Give appropriate credit, link the license and indicate changes. Third-party materials retain their own terms.
- To report a counterexample, open an issue with the theorem, rule seed, width, initial row, expected result and observed result. Corrections and alternative proofs are welcome. Please disclose substantive AI use and identify the checks you performed.

## 인용과 재사용

외부 심사 전 연구 초안입니다. 실험 방법과 프로그램 설계에 저자가 참여했고 수식 도출, 증명 초안, 코드, 원고와 번역 등 대부분을 ChatGPT가 수행했습니다. 자세한 내용은 11쪽을 참고하세요. 인용 시 JeongDH, 제목, 버전과 사용한 릴리스 주소를 기재해 주세요. 프로그램과 검산 코드는 MIT, 논문·문서·표·로그는 적용 가능한 권리 범위에서 CC BY 4.0을 따릅니다. 수정·재배포 시 각 조건을 지켜 주세요.

## Reproduction guide / 재현 안내

## English

Read Q8-v1.1-EN.pdf for the full paper or Q8-v1.1-KO.pdf for the Korean edition. Both editions share theorem, equation, table and page numbers. The first page links to the three results and the appendix. These drafts have not been peer reviewed. No registration or affiliation is implied.

### Reproduction
Use Python 3.9 or newer with assertions enabled. No third-party Python packages are required. Run from this directory.

    python audit.py
    python independent.py
    python audit.py 3

The expected counts for width three are 248 and 200. The logs record both full checks. The first script regenerates local tables from the quaternion coefficients. The second counts closed spatial walks directly and traverses entire functional graphs for four representatives at widths 1 through 6. It also computes the even power sum for V by squaring the roots. If x³+x²+x−1=0, then y=x² satisfies y(y+1)²=(1−y)².

Keep table codes as text in rules96.csv. In the order 1,−1,i,−i,j,−j,k,−k, entry 8c+r (zero-based) gives f(c,r). The first eight entries encode p. Each line of independent.log gives (sign, whether p(sign)=1), width, the number of initial configurations reaching the period bound, and the number of all initial configurations. Each class uses the first matching table in the CSV.

### Editing
Use XeLaTeX twice per source with a complete TeX Live installation including TikZ and hyperref. The Korean edition additionally uses xetexko, ko.TeX and Noto Serif CJK KR / Noto Sans CJK KR. Only include a DOI if assigned to this work. Check the fixed page count and navigation after layout changes.

## 한국어

Q8-v1.1-KO.pdf는 한국어판, Q8-v1.1-EN.pdf는 영문판입니다. 양쪽 모두 첫 페이지의 정리별 안내에서 본문으로 이동합니다. 동료 심사를 거치지 않은 연구 초안이며 기관 소속이나 등록을 표시하지 않았습니다.

### 검산
압축을 해제한 후 Python 3.9 이상에서 위 세 명령을 실행합니다. 별도 패키지는 필요하지 않습니다. 최적화 옵션은 사용하지 마세요. 폭 3에서 두 부호의 순환 행 수는 각각 248과 200입니다. audit.py는 계수에서 전이표를 다시 생성합니다. independent.py는 공간 그래프에서 닫힌 경로를 세고 대표표 네 개에서 폭 1~6의 전체 상태 그래프를 검사합니다. 두 검산 기록은 같은 이름의 log 파일에 있습니다.

CSV의 table은 첫 0이 사라지지 않게 문자열로 읽습니다. 원소 순서는 1,−1,i,−i,j,−j,k,−k입니다. 0부터 세어 8c+r 위치가 f(c,r)이고 처음 여덟 자리가 p입니다. independent.log에는 (부호, p(부호)=1 여부), 폭, 주기 상한에 도달하는 초기 행 수, 총 초기 행 수가 차례로 나옵니다. 각 유형에서 CSV의 첫 표를 사용합니다.

### 편집
TeX Live에서 각 원본을 XeLaTeX으로 두 번 조판합니다. 한국어판은 xetexko, ko.TeX과 Noto Serif CJK KR 및 Noto Sans CJK KR 글꼴이 필요합니다. 실제로 부여된 DOI만 기재합니다. 편집 후 페이지 수와 이동 링크를 다시 확인합니다.

## QuatLab • Appendix C–D / 부록 C–D

Open index.html locally. The embedded QuatLab interface is in Korean. The research copy is included for replication. No public deployment is implied.

| Korean control | English | Setting |
|---|---|---|
| 점화식 입력 → 점화식 시드 → 점화식 적용 | Equation editor → rule seed → apply | Paste a Q1 seed from Table 5 |
| 원형 | Wrap | On |
| 초기 상태 | Initial state | 시드 무작위 (seeded random) |
| 초기 시드 | Initial seed | 1151 |
| 세대 수 | Generations | 512 |
| 격자 폭 | Width | 5, 61, 120 |
| 노이즈 생성 · 필터 | Noise and filters | Off |

Run with Node.js in the extracted directory to check the embedded JavaScript against rules96.csv and reproduce Table 7. Use the supplied original HTML. No third-party modules are required.

    node verify-seeds.cjs

The original exploratory rules Q1-101607-LLL and Q1-376923-LRL are outside the classification. See page 11 for the contribution statement. The author proposed the experimental approach and contributed to building the test program. ChatGPT performed most of the research and writing, including formulation, proof drafts, implementation, translation and typesetting. No independent peer review is claimed.

압축을 푼 뒤 index.html을 열면 연구에 사용한 한국어 QuatLab을 이용할 수 있습니다. 표 5의 시드를 적용하고 위 표대로 설정합니다. Node.js에서 위 명령을 실행하면 내장 엔진의 전이표와 표 7의 재현값을 확인합니다. 검산 결과는 seeds.log에 있습니다. 초기 탐색 규칙 두 개는 96개 전이표에 포함되지 않습니다. 기여와 외부 검증 상태는 원고 11쪽에 공개했습니다.
