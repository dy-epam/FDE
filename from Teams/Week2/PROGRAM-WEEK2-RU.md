# Подробная программа 2-й недели (ATX) + описание файлов

## 1) Цель недели

За неделю нужно научиться переводить "как работа описана в SOP" в "как работа реально выполняется", а затем:
- декомпозировать когнитивную работу (JtD, зоны, брейкпоинты),
- оценить делегируемость задач агентам,
- выбрать приоритетную точку внедрения (Volume x Value),
- собрать Agent Purpose Document, готовый к build-loop и защите на Gate 2.

Ключевой принцип: **lived work > documented work**.

---

## 2) Результат к пятнице (Gate 2)

За 3 часа нужно сдать 7 артефактов:
1. Cognitive Load Map
2. Delegation Suitability Matrix
3. Volume x Value Analysis
4. Agent Purpose Document
5. System/Data Inventory
6. Discovery Questions для главного стейкхолдера
7. `CLAUDE.md`

Дополнительно: 10-минутный live clarification раунд с коучем в роли стейкхолдера.

---

## 3) Программа по дням

## Понедельник (Week 2): разгон и рамка

**Фокус дня**
- Понять метод ATX и критерии Gate 2.
- Выбрать 1 практический сценарий для глубокой отработки.
- Сформировать гипотезы и план discovery.

**Что сделать**
- Прочитать пакет ATX (`references/*`) в таком порядке:
  - `atx-concepts.md`
  - `atx-assessment.md`
  - `atx-scoring.md`
  - `atx-agent-mapping.md`
  - `atx-economics.md` (как минимум обзорно)
- Прочитать:
  - `discovery-questioning-patterns.md`
  - `spec-ambiguity-vs-builder-mistakes.md`
- Выбрать сценарий из `enriched_scenarios.md`.
- Запустить первичную AI-элицитацию (stakeholder role-play) и выписать пробелы.

**Выход дня**
- Черновик Points of Pain (1 страница).
- Список неизвестных и предположений с уровнем уверенности.
- 10-15 discovery-вопросов, влияющих на дизайн.

**Критерий "день сделан"**
- Есть выбранный сценарий + понятная карта "что еще нужно выяснить", а не только пересказ брифа.

---

## Вторник (Week 2): когнитивная декомпозиция

**Фокус дня**
- Сделать скелет будущего Gate-пакета: когнитивная карта и первая версия делегирования.

**Что сделать**
- На реальных кейсах из артефактов сценария:
  - выделить JtD,
  - разложить по микрозадачам,
  - отметить cognitive zones и breakpoints.
- Для каждой микрозадачи оценить:
  - cognitive load,
  - input structure,
  - determinism,
  - exception rate,
  - latency,
  - risk/compliance,
  - tool/API coverage.
- Собрать v1 Delegation Suitability Matrix с архетипами:
  - Human Only
  - Human-led + Automation Support
  - Human-led + Agent Support
  - Agent-led + Human Oversight
  - Fully Agentic

**Выход дня**
- Черновик Cognitive Load Map (v1).
- Черновик Delegation Matrix (v1).
- Комментарии по спорным границам делегирования.

**Критерий "день сделан"**
- Не все задачи помечены как fully agentic; есть осознанные ограничения и зоны эскалации.

---

## Среда (Week 2): калибровка через коуча и уточнение границ

**Фокус дня**
- Проверить качество discovery-вопросов и убрать "иллюзии понимания".

**Что сделать**
- До midpoint-чекпоинта:
  - провести еще 1-2 раунда AI role-play,
  - выделить вопросы, которые реально меняют архитектуру.
- На чекпоинте с коучем:
  - задать самые "дизайн-критичные" 1-2 вопроса,
  - зафиксировать новые факты отдельно от предположений.
- После чекпоинта:
  - обновить Cognitive Load Map и Delegation Matrix,
  - зафиксировать anti-pattern риски ("все fully agentic", размытые escalation triggers).

**Выход дня**
- Cognitive Load Map (v2).
- Delegation Matrix (v2).
- Список проверенных/непроверенных допущений (журнал предположений).

**Критерий "день сделан"**
- Есть конкретные изменения после элицитации, а не косметическая правка формулировок.

---

## Четверг (Week 2): build-loop, peer review, доработка

**Фокус дня**
- Проверить buildability Agent Purpose Document и закрыть ключевые пробелы до Gate 2.

**Что сделать утром**
- Собрать Agent Purpose Document (v1):
  - purpose,
  - scope,
  - KPI,
  - failure modes,
  - autonomy matrix,
  - escalation triggers.
- Прогнать closed build loop через Claude Code:
  - что может построить сразу,
  - что требует уточнений,
  - что не может построить.
- Классифицировать проблемы по таксономии:
  - Spec Ambiguity
  - Builder Misread
  - Test Problem
  - Design Gap

**Что сделать днем**
- 14:15 CET: отправить артефакт на peer review.
- 14:30-16:00 CET: сделать 2 кросс-ревью по Gate 2-логике.
- 16:00-17:00 CET: встроить полученный фидбек.

**Выход дня**
- Agent Purpose Document (v2, после build-loop).
- Обновленные Cognitive/Delegation артефакты.
- Зафиксированные правки по peer-review.

**Критерий "день сделан"**
- Документ стал "buildable": понятные границы автономии, явные триггеры эскалации, понятная системная зависимость.

---

## Пятница (Week 2): Gate 2 execution

**Фокус дня**
- Отработать тайминг и качество deliverables под давлением.

**Рекомендуемый тайм-бокс на 3 часа**
- 00:00-00:25 — доменная ориентация (AI-ускорение, без затягивания).
- 00:25-01:10 — Cognitive Load Map + Delegation Matrix.
- 01:10-01:35 — Volume x Value + выбор приоритетной цели.
- 01:35-02:15 — Agent Purpose Document.
- 02:15-02:35 — System/Data Inventory.
- 02:35-02:50 — Discovery Questions.
- 02:50-03:00 — `CLAUDE.md` + финальная проверка целостности.

**После сдачи**
- Подготовить 5-7 острых discovery-вопросов для live clarification.
- Цель в live-round: снимать неопределенность, а не "демонстрировать эрудицию".

---

## 4) Ежедневный чек-лист качества

- Артефакты опираются на lived work (кейсы, артефакты, противоречия), а не только SOP.
- Есть явно отмеченные предположения с уровнем уверенности и планом проверки.
- Делегирование калибровано: не "тотальная автономия", а осознанная матрица контроля.
- Учет риска и compliance встроен в design, а не добавлен "для вида".
- Экономическая логика есть хотя бы на уровне sanity-check (время, объем, потенциальный эффект).

---

## 5) Быстрый план подготовки к Gate 2 (вечер четверга / утро пятницы)

- Перечитать 2-3 ключевых паттерна ошибок из peer-review.
- Проверить, что умеете быстро собирать:
  - 1 страницу lived-process narrative,
  - 1 таблицу delegation suitability,
  - 1 автономность матрицу с escalation triggers.
- Подготовить шаблоны заголовков под все 7 deliverables заранее.

---

## 6) Описание файлов в `from Teams/Week2`

### Основные файлы

- `README-Participants-Week2.md`  
  Главный ориентир недели: цели, календарь, формат peer-review, требования Gate 2, список deliverables и ресурсная библиотека.

- `enriched_scenarios.md`  
  Набор обогащенных практических сценариев (7 доменов) с рабочими потоками, объемами, stakeholder-контекстом и "живыми" артефактами для тренировки discovery и ATX-картирования.

- `discovery-questioning-patterns.md`  
  Практический playbook для discovery-интервью: broad->narrow->probe funnel, вопросы по ATX-измерениям, техника lived vs documented probing, структура 60-минутного звонка.

- `spec-ambiguity-vs-builder-mistakes.md`  
  Таксономия диагностики проблем в build-loop: как отличать неоднозначность спецификации, ошибку исполнителя, дефект теста и design gap; что исправлять в каждом случае.

### Справочники `references/`

- `references/atx-concepts.md`  
  Базовая философия ATX: когнитивная работа как объект трансформации, lived vs documented work, делегационные архетипы, control planes и идея компаундирования платформенных активов.

- `references/atx-assessment.md`  
  Процесс оценки в 4 фазах: discovery -> cognitive mapping -> delegation qualification -> prioritisation; что спрашивать и какие артефакты выпускать на каждом этапе.

- `references/atx-agent-mapping.md`  
  Переход от use case к проектируемому агенту: Agent Purpose Document, Activity Catalog, Autonomy Matrix, System/Data Inventory, контекстная инженерия и roadmap reuse.

- `references/atx-scoring.md`  
  Правила gating и приоритизации: suitability gate, шкалы Volume и Non-Determinism, формула агентной ценности, предварительная TCO/ROI-оценка, wave sequencing.

- `references/atx-economics.md`  
  Экономика digital labour: baseline cost, token/tool/infra/HITL модель, payback/ROI, sensitivity-сценарии, self-financing roadmap и операционная калибровка метрик.

---

## 7) Рекомендуемый порядок чтения (если времени мало)

1. `README-Participants-Week2.md`
2. `references/atx-concepts.md`
3. `references/atx-assessment.md`
4. `discovery-questioning-patterns.md`
5. `references/atx-scoring.md`
6. `references/atx-agent-mapping.md`
7. `spec-ambiguity-vs-builder-mistakes.md`
8. `enriched_scenarios.md` (выбранный сценарий глубоко)
9. `references/atx-economics.md` (для усиления бизнес-части)

Этот порядок дает максимальный прирост к качеству Gate 2 в ограниченное время.

---

## 8) Перевод документов из `references/`

Ниже — перевод ключевого содержания всех файлов из `from Teams/Week2/references`.

### `references/atx-concepts.md` — перевод

**Концепции ATX**

- **Три фактора производства:**  
  1) традиционное ПО (детерминированное),  
  2) масштабирование людьми,  
  3) цифровой труд (GenAI-агенты).  
  Агенты статистические по природе, поэтому надежность достигается через guardrails, тесты и операционный контроль.

- **Почему цифровым трудом нужно владеть:**  
  готовые вендорские агенты создают lock-in, зависимость от коммерческой модели вендора, слабый контроль и отсутствие компаундирования.  
  Владение означает контроль над оркестрацией, границами делегирования, промптами, tool-интерфейсами, evaluation и governance.

- **Почему проваливается "spray and pray AI":**  
  нет ясной проблемы, плохие данные, pilot paralysis, недооценка ресурсов, орг-разрыв бизнес/тех, technology-first мышление.  
  ATX лечит это структурно: бизнес-цель -> экономика -> компаундируемая платформа.

- **Compounding thesis:**  
  общие платформенные активы (интеграции, retrieval, eval, governance) делают следующие агенты быстрее и дешевле.

- **Когнитивная работа vs процесс:**  
  автоматизация процессов не покрывает интерпретацию, исключения и суждения.  
  ATX анализирует именно когнитивный труд.

- **Lived vs documented work:**  
  важно картировать, как работа реально выполняется, а не как описана в SOP.

- **JtD как когнитивный контракт для исполнителя:**  
  JtD фиксирует целевой результат и условия принятия решения, а не отдельный шаг процесса.  
  Это базовая единица делегирования.

- **Cognitive zones и breakpoints:**  
  зоны — кластеры когнитивной активности;  
  брейкпоинты — точки передачи контроля, где рождается ценность или риск.

- **Архетипы делегирования:**  
  Human Only; Human-led + Automation Support; Human-led + Agent Support; Agent-led + Human Oversight; Fully Agentic.

- **Control planes:**  
  SaaS ecosystem / Hyperscaler / Independent agentic platform.  
  Если работа кросс-системная, контроль должен быть у предприятия.

- **Экономика цифрового труда:**  
  стоимость = токены + tool calls + инфраструктура + residual HITL.  
  Экономика должна сходиться до выхода в прод.

- **AI-native enterprise:**  
  организация, где цифровой труд встроен в operating model и постоянно улучшается.

### `references/atx-assessment.md` — перевод

**ATX Business Assessment (4 фазы)**

- **Фаза 1: Discovery (понимание боли)**  
  Цель: найти задачи с высокой когнитивной нагрузкой, трением и стоимостью.  
  Интервью-блоки: объем/время, когнитивная природа, данные/системы, риск/compliance, орг-факторы.  
  Выход: Points of Pain inventory.

- **Фаза 2: Cognitive Load Mapping**  
  Цель: декомпозировать процесс в JtD, зоны, микрозадачи и брейкпоинты.  
  Для микрозадач фиксируются: cognitive load, структура входов, determinism, exception rate, turn-taking, latency, risk, tool/API availability.  
  Выход: Cognitive Load Map + topology + lived-process narrative.

- **Фаза 3: Delegation Qualification**  
  Цель: определить безопасный уровень делегирования по задачам.  
  Оценка по измерениям suitability: input structure, determinism, tool coverage, context complexity, exception rate, latency, risk/compliance.  
  Назначается архетип делегирования с обоснованием.  
  Anti-pattern: если достаточно rules/RPA, агент не нужен.

- **Фаза 4: Candidate Prioritisation**  
  Цель: выбрать, что делать первым.  
  Используется Volume x Value сетка (частота x недетерминированная сложность), затем feasibility scoring (данные, интеграции, риск, readiness, TCO).  
  Выход: приоритизированный шортлист + логика wave sequencing.

### `references/atx-agent-mapping.md` — перевод

**Agent Mapping: от use case к дизайну агента**

- **Назначение:** превратить "что делегировать" в "что конкретно строить".

- **5 обязательных элементов enterprise-агента:**  
  Purpose, Scope, Context, Tools, Governance.  
  Отсутствие любого элемента -> демо-бот, а не production-агент.

- **Agent Purpose Document** должен включать:  
  имя агента, JtD, бизнес-контекст, цели, KPI (accuracy/coverage/throughput/cost/HITL rate), failure modes, архетип делегирования, escalation triggers.

- **Agent Activity Catalog:**  
  полный перечень микрозадач с типом (Reasoning/Retrieval/Decision/Action/Generation), уровнем делегирования, данными, инструментами и риском.

- **Autonomy Matrix (Decision Authority):**  
  1) агент решает сам,  
  2) агент действует и уведомляет постфактум,  
  3) агент предлагает — человек утверждает,  
  4) человек перехватывает.

- **System/Data Inventory:**  
  для каждой системы фиксируется: какие данные нужны, тип доступа, доступность, gap/risk.  
  Общие интеграции помечаются как shared (это база компаундирования).

- **Context Engineering Design:**  
  архитектура памяти (in-context, episodic, semantic, procedural), стратегия retrieval, принципы системного промпта, guardrails, structured outputs, token discipline.

- **Compounding Roadmap:**  
  Wave 1 (фундамент и переиспользуемые активы) -> Wave 2 (re-use + расширение) -> Wave 3 (мультиагентные workflow).  
  Нужна матрица reuse интеграций.

- **Перед разработкой должны быть готовы 6 артефактов:**  
  Purpose Doc, Activity Catalog, Autonomy Matrix, System/Data Inventory, Context Design, Compounding Roadmap.

### `references/atx-scoring.md` — перевод

**ATX Use Case Scoring**

- **Шаг 1: Suitability gate**  
  Кейс не подходит, если: решается rules/RPA, не делегируем по природе, нет доступных интеграций, экстремальный compliance-риск без governance.  
  Для прохода нужны минимум Medium по Input Structure, Decision Determinism, Tool Coverage и отсутствие hard blocks по рискам.

- **Шаг 2: Volume x Value scoring**  
  Volume (1-5) по частоте; Non-Deterministic Decision Effort (1-5) по уровню reasoning.  
  Agentic Value Score = Volume x Non-Determinism (1-25).  
  Интерпретация:  
  - >=15: сильный агентный кандидат  
  - 8-14: возможно, проверять экономику  
  - <8: обычно rules/RPA или не автоматизировать

- **Шаг 3: TCO и ROI**  
  Сначала baseline cost (человеческая стоимость), затем agent cost per case: tokens + tools + infra + HITL.  
  Считаются annual saving, payback period, Year 1 ROI, 3-year ROI.  
  Экономический gate: положительная/допустимая окупаемость + валидированный operating point (accuracy/cost) + учтенный HITL.

- **Шаг 4: Strategic sequencing**  
  Волны внедрения определяются по self-financing ROI, reuse интеграций, риску, data readiness, организационной готовности.  
  Wave 1 должна быть самоокупаемой и строить платформенный фундамент.

- **Шаблон оценки use case включает:**  
  gate-оценки, скоринги, экономику, wave, зависимости, архетип делегирования и рекомендованный следующий шаг.

### `references/atx-economics.md` — перевод

**ATX Economics**

- **Экономическая логика цифрового труда:**  
  у агента переменная стоимость на когнитивный акт, в отличие от RPA (высокий upfront, почти нулевой marginal) и людей (линейный рост затрат с объемом).

- **Шаг 1: Baseline cost model**  
  cost per case = время на кейс x fully loaded hourly cost;  
  annual baseline = cases/year x cost per case.  
  Учитывать косвенные эффекты: queue cost, error/rework cost, opportunity cost.

- **Шаг 2: Token economics model**  
  Считать input/output токены, tool calls, infra allocation, HITL cost.  
  Итог: total agent cost per case = token + tools + infra + HITL.

- **Шаг 3: ROI business case**  
  annual saving = baseline - agent cost;  
  payback = build cost / annual saving;  
  считаются Year 1 и 3-year ROI.  
  Обязательно делать sensitivity (консервативный/базовый/оптимистичный сценарии).

- **Шаг 4: Self-financing roadmap**  
  ранние use cases должны финансировать последующие волны;  
  reuse интеграций и платформенных компонентов снижает стоимость Wave 2+.

- **Шаг 5: Калибровка на реалистичных тестах**  
  до продакшна измеряются accuracy, tokens/case, HITL rate, latency, exception rate и сверяются с бизнес-кейсом.

- **Sigma/variance в операциях:**  
  агент выдает распределение результатов, поэтому ширину вариативности нужно настраивать (model choice, temperature, retrieval precision, prompt constraints, validation).

- **Экономическое управление в проде:**  
  ежемесячный контроль cost/case и token trend, квартальный пересмотр HITL rate, пересчет экономики при изменении моделей и объемов.
