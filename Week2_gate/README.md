# Week 2 Gate — Скрипт защиты (ATX)

## 1) Цель защиты в одной фразе

Показать, что оценка сделана по ATX-методологии от **lived work** (как работа реально выполняется), а не от формальных SOP, и что выбор агентного направления обоснован по объему, ценности, делегируемости и системным ограничениям. (ATX Assessment: "Critical principle: start from lived work, not documented processes.")

---

## 2) Как я выполнял задачу (последовательность шагов)

### Шаг 1. Discovery и рамка задачи

- Зафиксировал контекст из `Gate2-Participant-Pack.md`: 4 потока Customer Operations, ограничения систем, ожидание live-defense.
- Сразу принял методологический принцип ATX: сначала реальная работа и разрывы, потом автоматизация. (ATX Assessment: "start from lived work, not documented processes."; Discovery Questioning Patterns: "Lived process > documented process.")
- Собрал входной материал в `discovery/scenario-input.md` как единый источник фактов и артефактов.

**Ключевое решение:** не делать дизайн "от идеального процесса", а строить его от наблюдаемых кейсов и противоречий. (Discovery Questioning Patterns: "Documented processes are often missing... Lived processes reveal where complexity and cognitive load actually sit.")

### Шаг 2. Cognitive Load Map

- Декомпозировал потоки в `01-cognitive-load-map.md`:
  - глубокий разбор S1 (ETA inquiries) и S2 (delivery exceptions),
  - сводный разбор S3/S4,
  - карта микрозадач, зон и breakpoint'ов.
- Отдельно вынес разрывы documented vs lived: (ATX Assessment, Phase 2 Step 1: "Walk through a real case (not an SOP)...")
  - GPS есть в driver app, но не в CRM (ручной звонок в dispatch),
  - SOP ссылается на выведенный из эксплуатации DispatchHub,
  - секция 4.3 по damaged consignments фактически пустая.

**Ключевое решение:** считать эти разрывы структурными ограничителями делегирования, а не "мелкими недочетами". (ATX Scoring: "Critical data or system integrations are unavailable... -> blocked")

### Шаг 3. Delegation Suitability Matrix

- В `02-delegation-suitability-matrix.md` оценил кластеры по 5 измерениям: rule clarity, volatility, risk/compliance, data readiness, reversibility.
- Назначил архетипы делегирования по кластерам (не по желанию, а по ограничениям): (ATX Assessment: "Delegation archetype assignment")
  - есть зоны `AGENT_LED_WITH_OVERSIGHT`,
  - много зон `HUMAN_LED_WITH_AGENT_SUPPORT`,
  - критические участки остались `HUMAN_ONLY`.
- Сделал явную anti-pattern проверку: почему здесь нельзя честно поставить "все fully agentic". (ATX Assessment: "Anti-pattern check: If a task could be solved with static rules, RPA, or a simple script — do not build an agent.")

**Ключевое решение:** защитить границы автономии, даже если это снижает "вау-эффект". (ATX Agent Mapping: "Autonomy Matrix... operational contract between the agent and the organisation.")

### Шаг 4. Volume x Value и приоритизация

- В `03-volume-value-analysis.md` сравнил 4 потока по объему, ценности и реализуемости. (ATX Assessment, Phase 4: "Volume × Value grid"; ATX Scoring, Step 2: "Volume × Value scoring")
- Выбрал приоритет: **S1 ETA inquiries** как Wave 1.
- Обосновал runner-up: S2 только в части intake/classification, не full-resolution.

**Ключевое решение:** брать не "самый сложный и громкий" поток, а поток с максимальной вероятностью быстрой и безопасной ценности. (ATX Scoring, Step 4: "Wave 1 (self-funding foundation): Highest ROI, lowest integration complexity")

### Шаг 5. Agent Purpose Document

- Зафиксировал в `04-agent-purpose-document.md` спецификацию агента Apex ETA Lookup Agent: (ATX Agent Mapping: "Complete one per agent.")
  - purpose,
  - scope/non-goals,
  - activity catalog,
  - KPI,
  - autonomy matrix,
  - escalation triggers,
  - failure modes,
  - split buildability (Wave 1 vs Wave 2).

**Ключевое решение:** запретить autonomous send клиенту и закрепить human approval как обязательный контроль. (ATX Agent Mapping: "AGENT PROPOSES, HUMAN APPROVES BEFORE ACTION")

### Шаг 6. System/Data Inventory

- В `05-system-data-inventory.md` описал зависимости и состояние доступа: (ATX Agent Mapping: "System and Data Inventory")
  - CRM read/write — основа Wave 1,
  - driver app API — критический блокер Wave 2,
  - dispatch console — вне досягаемости для надежной автоматизации,
  - Aurum — batch-only, no real-time API, no write.
- Для legacy Aurum отдельно прописал: что агент может и чего принципиально не может.

**Ключевое решение:** не "обещать через AI то, что ломается об архитектуру legacy". (ATX Scoring, Step 1: "Critical data or system integrations are unavailable... -> blocked")

### Шаг 7. Discovery questions для live-round

- В `06-discovery-questions.md` сформировал вопросы, которые реально меняют дизайн: (Discovery Questioning Patterns: "The diagnostic question is not 'what should we build?' It is 'where is human attention, judgment, and pattern-matching being consumed by tasks that an AI agent could perform, decide, or coordinate?'")
  - driver app API (Q1),
  - dispatch console API (Q2),
  - credit authority (Q3),
  - damaged consignments ownership (Q4),
  - root causes прошлых провалов (Q5),
  - governance по Sandra (Q6),
  - Aurum modernization horizon (Q7).
- Добавил top-5 на 10-минутный слот.

**Ключевое решение:** задавать не общие, а design-sensitive вопросы, где ответ меняет архитектуру/архетип делегирования. (Discovery Questioning Patterns: "The diagnostic question is not 'what should we build?' It is 'where is human attention, judgment... being consumed'")

---

## 3) Главные решения, которые я буду защищать

1. **Primary target = S1 (ETA), а не billing/disptach.**  
   Причина: лучший баланс volume/value/feasibility для первого внедрения.

2. **"Не все fully agentic" — это зрелость, а не слабость.**  
   В текущем ландшафте есть hard constraints (Aurum, dispatch console, governance), поэтому часть задач честно остается HUMAN_ONLY/HUMAN_LED.

3. **Wave 1 и Wave 2 разведены.**  
   Wave 1: стандартные ETA-кейсы из CRM.  
   Wave 2: GPS narrowing только после подтверждения API в driver app.

4. **Governance встроен в дизайн, а не добавлен постфактум.**  
   Human approval, audit trail, escalation triggers и failure-mode handling встроены в базовую спецификацию.

5. **Legacy constraints не замаскированы.**  
   По Aurum зафиксирован реальный потолок автоматизации: аналитика/поддержка решений возможна, автономное разрешение споров — нет.

(ATX Assessment, Phase 4: "Feasibility scoring"; ATX Scoring, Step 1: "Critical data or system integrations are unavailable with no realistic path -> blocked"; ATX Agent Mapping: "Absent governance = production liability")

---

## 4) Короткий устный нарратив (2-3 минуты)

"Я шел по ATX-цепочке: discovery -> cognitive mapping -> delegation -> prioritization -> agent spec -> system/data gaps -> discovery questions.  
В cognitive map я специально искал различия между documented и lived work, и это определило ключевые ограничения: устаревший SOP, ручные мосты между системами и legacy-блокеры в billing.  
Далее в delegation matrix я не завышал автономию: назначал архетипы только там, где есть rule clarity, доступные данные и приемлемый риск.  
На volume x value я выбрал S1 ETA как самый реалистичный Wave 1: большой поток, понятная ценность, достижимая интеграция через CRM.  
Затем формализовал agent purpose с KPI, autonomy matrix, escalation triggers и failure modes, чтобы из документа можно было начинать реализацию.  
Отдельно зафиксировал системные ограничения и design-sensitive вопросы для Sarah, которые в live-round могут изменить Wave 2 и долгосрочную roadmap."

---

## 5) Ответы на вероятные вопросы комиссии

### Почему не billing как первый приоритет, если там высокий value?

Потому что Aurum архитектурно ограничивает автоматизацию: нет real-time API, нет write-path, batch-lag и ручные тикеты на изменения. Это ceiling, а не "еще один backlog item". (ATX Scoring: "Critical data or system integrations are unavailable... -> blocked")

### Почему не dispatch adjustments?

Высокий риск/регуляторная чувствительность + не подтверждена API-доступность dispatch console. Это не стартовая зона для trust-building после двух неудачных инициатив. (ATX Assessment, Delegation Qualification: "Risk/compliance... high-consequence"; ATX Scoring, Step 4: "Low compliance risk" for early wave)

### Почему нет fully agentic зон?

Полностью автономная зона требует одновременно высокой rule clarity, низкой вариативности исключений, низкого риска и надежного доступа к данным/системам. В данном сценарии эти условия системно не выполняются. (ATX Assessment: "Fully Agentic: all dimensions at Medium or High")

### Что даст Wave 1 бизнесу?

Быстрый и безопасный выигрыш на самом частом потоке (ETA): сокращение ручного lookup-цикла, ускорение ответов клиентам, снижение нагрузки на операторов и демонстрация управляемого качества через HITL. (ATX Scoring, Step 4: "Wave 1 (self-funding foundation)")

---

## 6) Что важно проговорить в конце защиты

- Дизайн умышленно "честный к ограничениям": это снижает риск повторить провалы chatbot/RPA. (ATX Scoring, Step 1: "Suitability gating")
- Архитектура компонуется по волнам: сначала доказуемая ценность, потом расширение автономии. (ATX Agent Mapping: "Compounding Roadmap")
- Ключевые неизвестные уже упакованы в приоритезированные discovery-вопросы, поэтому следующий шаг понятен и управляем. (Discovery Questioning Patterns: "The Funnel Pattern: broad -> narrow -> probe")

