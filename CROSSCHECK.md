# Q8-CA v1.1 • Supplementary verification / 추가 검산

This supplement is separate from the manuscript. It checks consequences of the stated results directly from the 96 CSV tables. It uses no simulator or Python modules from the original manuscript. The same AI system produced the manuscript and this additional code. No third-party review is implied.

원고와 같은 AI 시스템이 수행한 추가 검산이다. 원고의 엔진이나 검산 모듈을 불러오지 않고 전이표에서 직접 계산한다. 독립적인 외부 심사는 아니다.

## Reproduce / 재현

Use Python 3.9+ with SymPy 1.14.0. Keep rules96.csv in the same folder. / 아래 명령을 실행한다.

    python -m pip install sympy==1.14.0
    python crosscheck.py

## Theorem 2 / 정리 2

Let e denote the sign. On the 64 ordered pairs put an edge (a,b) → (b,c) exactly when f(f(a,b),f(b,c))=eb. The program computes this adjacency matrix's characteristic polynomial using exact integer arithmetic. It compares it to

    x^32 (x^2−6x+1) (x^3+x^2+3x−1)^2 (x^3+ex^2+3x+e)^4
         (x−1)^6 (x+1)^2 (x−e)^4.

The cubic for the squared roots in V follows by multiplying the defining polynomial evaluated at t and at −t, then putting x=t² and adjusting the sign. For W the roots are scaled by e. The factors have total degree 64. Taking power sums reproduces formula (3) for every positive width, since tr(A^N) counts rooted closed walks. This check uses the recurrence criterion of Theorem 1, not its necessity classification.

각 닫힌 경로는 시작점을 지정한 원형 행에 대응한다. V의 근을 제곱한 것과 W의 근에 부호를 곱한 것이 위 두 삼차식의 근이다. 특성다항식이 일치하면 양의 정수 N마다 N제곱 대각합이 식 (3)과 일치한다. 이 결론은 정리 1의 순환 판정을 사용하며 96개 외에 다른 표가 없다는 분류의 필요조건을 대신하지 않는다.

## Theorems 1 and 3 / 정리 1과 3

For all triples and quadruples we check marker propagation and the local identities underlying stabilization, in the original site coordinates. Two separate histograms of outputs of marked-free blocks give the mass of the locally certified mismatch for both comparisons and signs. The exact mass is (7/8)^6. The geometric placement of disjoint blocks and the argument over prime divisors still rely on the proof in Sections 7–8.

세 칸 및 네 칸 입력을 열거하여 표시 전파와 국소 고정에 쓰이는 항등식을 확인한다. 무표시 블록의 출력 빈도 두 개를 조합하여 비교 방식과 부호별로 불일치 사건의 확률 (7/8)^6을 검산한다. 서로소 블록 배치, 소인수별 합집합 상계는 원고의 일반 논증에 의존한다.
