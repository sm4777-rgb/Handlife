# 손금도사

두 손바닥 사진에서 손금을 찾아 쉬운 말로 풀어 주는 한국어 웹앱입니다. 재미로 보는 놀이이며 미래를 맞히는 것은 아닙니다.

## 하는 일

- 손 관절을 자동으로 찾아 손의 방향과 크기를 맞춥니다. 못 찾으면 점 세 개를 직접 놓습니다.
- 사진의 실제 주름을 재서 생명선, 두뇌선, 감정선, 운명선, 재물선을 긋습니다.
- 옆면 사진에서 결혼선 후보를 찾습니다.
- 선이 어긋나면 손가락으로 따라 그어 고칩니다. 가까운 주름에 저절로 붙습니다.
- 선의 모양을 바탕으로 풀이, 나이별 흐름, 새해 운을 보여 줍니다.

## 실행 환경

풀이 글과 선 확인은 claude.ai 아티팩트가 제공하는 `window.claude`(`sample` 기능, 이미지 사용)로 합니다. **GitHub Pages 같은 일반 웹 주소에서는 화면과 선 설명은 열리지만 손금 풀이는 되지 않습니다.** 그곳에서 풀이까지 쓰려면 Claude API를 부르는 서버를 따로 만들어야 합니다. API 키는 `index.html`에 넣지 마세요. 누구나 볼 수 있습니다.

로컬에서 화면을 볼 때는 파일을 바로 열지 말고 간단한 서버를 씁니다.

```sh
python3 -m http.server 8000
```

그다음 브라우저에서 `http://localhost:8000`을 엽니다.

## 파일

| 파일 | 내용 |
| --- | --- |
| `index.html` | 앱 전체 (화면, 스타일, 코드, 그림) |
| `mp/` | 손 관절 찾기 (MediaPipe Hands). 빌드 없이 그대로 씁니다 |
| `.gitignore` | 손 사진이 실수로 올라가지 않게 이미지 파일을 막습니다 |

## 코드에서 찾아보기

`index.html` 안의 함수입니다.

| 함수 | 하는 일 |
| --- | --- |
| `joints`, `auto` | 손 관절을 찾아 기준점 만들기 |
| `grain` | 주름의 깊이와 방향 재기 |
| `ROAD`, `trace`, `find` | 줄마다 지나갈 길을 정하고 가장 잘 이어진 주름 고르기 |
| `hug`, `fixLine` | 손으로 그은 선을 주름에 붙이기 |
| `pickAll` | 찾은 선을 Claude에게 확인받기 |
| `read` | 전체 풀이 순서 |

## 사진과 개인 정보

사진과 풀이는 쓰는 사람의 브라우저에만 저장합니다. 풀이할 때는 사진을 Claude에게 보냅니다. 이 저장소에는 손 사진이 들어 있지 않습니다.

## 가져다 쓴 것

- MediaPipe Hands 0.4.1675469240, Copyright The MediaPipe Authors, Apache License 2.0 (`mp/LICENSE`). https://www.npmjs.com/package/@mediapipe/hands
- 손 그림: WebXR Input Profiles generic-hand, Copyright (c) 2019 Amazon, MIT License. 전문은 `index.html`의 스크립트 첫머리에 있습니다. https://www.npmjs.com/package/@webxr-input-profiles/assets
- 글꼴 Do Hyeon, IBM Plex Sans KR: Google Fonts에서 불러옵니다.
