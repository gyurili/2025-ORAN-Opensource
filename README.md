# TrainingMgr LLM Agent  
_Natural Language → Feature Group & Model Registration Automation_

---

<br>

## 📖 소개

이 프로젝트는 **사용자의 자연어 요청**을 받아  
[DSPy](https://github.com/stanfordnlp/dspy) 기반 **ReAct 에이전트**가 이를 해석하고,   **Pydantic 스키마 검증**을 거쳐
**TrainingMgr API**로 Feature Group 생과 Model Registration을 자동화합니다.

에이전트는 내부적으로 두 가지 주요 툴을 제공합니다.

1. `create_feature_group` → FeatureGroupIntent 기반 피처그룹 생성  
2. `register_model` → ModelRegistrationIntent 기반 모델 등록  

<br>

모든 과정은 `DSPy ReAct Agent`가 사용자의 자연어 명령을 해석하여 적절한 API 호출로 변환하는 형태로 수행됩니다.

<br><br>

## 🧠 주요 동작 흐름
<p align="center">
<b>사용자 자연어 입력</b><br>
⬇️ <br>
<b>DSPy ReAct Agent</b> <br>(Query Interpretation)<br>
⬇️ <br>
<b>Pydantic Schema Validation</b><br>(FeatureGroupIntent / ModelRegistrationIntent)<br>
⬇️ <br>
<b>TrainingMgr REST API 호출</b><br>
⬇️ <br>
<b>Feature Group 또는 Model 등록 완료</b>
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/3a95ee64-6376-4a14-994f-de48f5a128cf" width="60%" alt="실행 결과">
</p>


<br><br>

## 🗂 디렉터리 구조

```
tm/trainingmgr/
├─ schemas/
│ └─ agent_schema.py # FeatureGroupIntent, ModelRegistrationIntent 스키마
├─ service/
│ └─ agent_service.py # DSPy Agent
└─ controller/
└─ agent_controller.py # Flask API 라우팅

```
