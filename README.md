# TrainingMgr LLM Agent  
_Natural Language → Feature Group Creation Automation_

---

<br>

## 📖 소개

이 프로젝트는 **사용자의 자연어 요청**을 받아  
[DSPy](https://github.com/stanfordnlp/dspy) 기반 **ReAct 에이전트**가 이를 해석하고,  
**Pydantic 스키마 검증**을 거쳐 **TrainingMgr API**로 Feature Group을 생성합니다.

구성은 아래 3개 파일 중심으로 이루어져 있습니다

- `tm/trainingmgr/schemas/agent_schema.py` → Pydantic 데이터 스키마 정의  
- `tm/trainingmgr/service/agent_service.py` → DSPy 에이전트 & Feature Group 생성 툴  
- `tm/trainingmgr/controller/agent_controller.py` → Flask 기반 API 엔드포인트

<br><br>

## 🗂 디렉터리 구조

```
tm/trainingmgr/
├─ schemas/
│ └─ agent_schema.py # FeatureGroupIntent 스키마
├─ service/
│ └─ agent_service.py # DSPy Agent / Feature Group Tool
└─ controller/
└─ agent_controller.py # Flask API 라우팅
```