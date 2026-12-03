<div align="center">

# 💣 Minesweeper of Doom

**불꽃이 튀는 픽셀 아트 지뢰찾기**

30 × 20 격자, 지뢰 100개. 칸을 열 때마다 터지는 불꽃 속에서 살아남으세요.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![pygame](https://img.shields.io/badge/pygame-2.x-2E8B57?style=flat-square)
![No AI](https://img.shields.io/badge/AI--free-code%20%26%20game-FF4757?style=flat-square)

<img src="docs/screenshots/gameplay.png" alt="게임 플레이 화면" width="720">

</div>

> [!IMPORTANT]
> **🙅 이 프로젝트는 README 작성을 제외하고 AI를 전혀 사용하지 않았습니다.**
> 게임 코드, 게임 로직, 디자인은 모두 사람이 직접 만들었습니다. AI의 도움을 받은 것은 이 `README.md` 문서뿐입니다.

---

## 📸 스크린샷

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/gameplay.png" alt="게임 플레이"><br>
      <b>게임 플레이</b><br>
      <sub>숫자를 단서로 지뢰 위치를 추리하고 깃발로 표시</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/gameplay_fire.png" alt="칸 여는 불꽃 효과"><br>
      <b>🔥 불꽃 효과</b><br>
      <sub>빈 칸을 누르면 주변이 한 번에 열리며 불꽃이 터짐</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="docs/screenshots/win.png" alt="승리 화면"><br>
      <b>WIN</b><br>
      <sub>모든 안전한 칸을 열면 클리어 시간 표시</sub>
    </td>
    <td align="center">
      <img src="docs/screenshots/lose.png" alt="패배 화면"><br>
      <b>LOSE</b><br>
      <sub>지뢰를 밟으면 게임 오버</sub>
    </td>
  </tr>
</table>

---

## 🎮 조작법

| 입력 | 동작 |
| :---: | :--- |
| <kbd>🖱️ 좌클릭</kbd> | 칸 열기 (빈 칸이면 주변 칸까지 연쇄로 열림) |
| <kbd>🖱️ 우클릭</kbd> | 깃발 꽂기 / 깃발 빼기 |
| <kbd>Space</kbd> | 승리·패배 화면에서 새 게임 시작 |
| <kbd>창 닫기 ✕</kbd> | 게임 종료 |

### 🧭 화면 읽는 법

| 위치 | 의미 |
| :--- | :--- |
| 헤더 왼쪽 (노란 숫자) | 지금까지 꽂은 깃발 수 |
| 헤더 오른쪽 (파란 숫자) | 경과 시간 (초) |

- **숫자**는 그 칸을 둘러싼 8칸 중 지뢰가 몇 개 있는지 알려줍니다.
- 지뢰가 아닌 칸을 **모두** 열면 승리합니다.
- 지뢰를 하나라도 열면 패배합니다.

---

## 🚀 실행 방법

**1. pygame 설치**

```bash
pip install pygame
```

**2. 프로젝트 폴더에서 실행**

```bash
git clone https://github.com/joshuajang2014-cpu/minesweeper-of-doom.git
cd minesweeper-of-doom
python main.py
```

> [!NOTE]
> 이미지·폰트·사운드를 상대 경로로 불러오기 때문에, 반드시 **프로젝트 폴더 안에서** `python main.py`를 실행해야 합니다.

---

## ⚙️ 난이도 바꾸기

[`constants.py`](constants.py)의 값을 바꾸면 판 크기와 지뢰 수를 조절할 수 있습니다.

```python
ROWS = 20          # 세로 칸 수
COLS = 30          # 가로 칸 수
MINE_COUNT = 100   # 지뢰 개수
CELL = 32          # 칸 하나의 픽셀 크기
```

---

## 📁 프로젝트 구조

```
minesweeper-of-doom/
├── main.py                  # 게임 루프, 입력 처리, 화면 그리기
├── constants.py             # 판 크기, 지뢰 수, 색상 등 설정 값
├── minesweeper_assets/
│   ├── cells/               # 칸 이미지 (숫자 1~8, 빈 칸, 닫힌 칸, 깃발, 지뢰)
│   ├── open_anim_fire/      # 칸을 열 때 나오는 불꽃 애니메이션 (7프레임)
│   ├── screens/             # 승리 / 패배 화면
│   ├── fonts/               # Silkscreen 픽셀 폰트
│   ├── sound/               # 배경음악, 효과음
│   └── header.png           # 상단 헤더
└── docs/screenshots/        # README용 스크린샷
```

---

## 🙏 크레딧

| 리소스 | 출처 |
| :--- | :--- |
| 이미지 에셋 | [1sunJ/pygame-tutorial-assets](https://github.com/1sunJ/pygame-tutorial-assets) |
| 폰트 | [Silkscreen](https://github.com/googlefonts/silkscreen) — SIL Open Font License 1.1 |
| 배경음악 | *8-bit game music* — dreamy_rabbit |
| 효과음 | *explode* — freesound_gamestudio |

<div align="center">
<br>

**Made by hand, not by AI. 💣**

</div>
