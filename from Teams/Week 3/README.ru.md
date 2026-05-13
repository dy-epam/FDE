# Неделя 3 — Сквозное AI-native взаимодействие

## Где вы сейчас

На неделях 1 и 2 вы отдельно отрабатывали две половины FDE-работы: написание buildable spec для агентного решения (неделя 1) и оценку бизнеса, чтобы спроектировать правильного агента (неделя 2). Неделя 3 соединяет это в полную дугу взаимодействия: messy discovery, production-grade specification, build-loop correction и stakeholder management на одной и той же задаче.

Неделя 3 также впервые требует диагностировать реальный build output, который (симулированный) builder создал по частичной спецификации. Вы прочитаете код, классифицируете, что пошло не так, и напишете корректирующий ответ в правильном тоне для каждой категории.

## Цель этой недели

Провести полное FDE-взаимодействие: от messy discovery через agentic solution design, production-grade specification, build-loop correction и stakeholder management. Решение, которое вы проектируете, должно быть **AI-native**: не традиционным ПО с прикрученными AI-функциями, а системой, где агенты являются основным механизмом создания ценности.

## К пятнице вы должны показать, что умеете:

- **Проходить реалистичный discovery-процесс** с неполной и противоречивой информацией
- **Проектировать агентное решение, которое решает реальную бизнес-проблему**, а не только заявленный запрос
- Создавать спецификации, достаточно точные для сборки AI coding agent
- **Диагностировать build-loop failures**: это пробел в спецификации, неверное прочтение builder, необоснованное добавление builder или проблема теста/окружения?
- Профессионально работать с **client pushback и давлением по scope**
- Писать **Architecture Decision Records** с явным анализом trade-off'ов
- **Самостоятельно замкнуть цикл на собственной спецификации в экзаменационных условиях**: честно диагностировать, что произвела ваша спецификация, даже если build сломан

## Календарь недели 3

Неделя 3 более структурирована, чем недели 1–2, потому что симуляция engagement требует согласованного тайминга. Общий недельный ритм сохраняется: ваша coach team подтверждает точную календарную дату для каждого virtual day в **Teams General channel** в начале недели, включая любые переносы из-за праздников.

| Виртуальный день, неделя 3 | Главное событие |
|---|---|
| **Понедельник, неделя 3** | Coach-led week orientation (1 час); начинается самостоятельная подготовка — прочитать build-loop diagnostic taxonomy от начала до конца и проверить свои Week 2 specs на неоднозначности |
| **Вторник, неделя 3** | Продолжение самостоятельной подготовки; production-spec-checklist audit любой draft spec, которую вы уже начали |
| **Среда, неделя 3 (до 09:00 CET)** | Отправить one-line classification prediction в critique pool *(см. "Required preparation" ниже)* |
| **Среда, неделя 3 (утро, 90 мин)** | **Whole-cohort coach-led build-review walkthrough** — живая диагностика свежего worked build output (fixture **Coffee Subscription Credit Handler**). Вы видите диагностический прием на полном fixture перед тем, как применить его самостоятельно. |
| **Среда, неделя 3 (день/после обеда)** | Самостоятельное build-loop exercise на *другом* fixture — **Cascade Public Libraries Hold Queue** (`W3D3-BuildLoop-Exercise.md`), который будет опубликован в конце утренней сессии. Отправить squad lead до конца среды. |
| **Четверг, неделя 3 (09:00 CET)** | **Публикуется Gate 3 scenario** — открыть `Gate3-Participant-Pack.md` (MedFlex healthcare staffing engagement). Прочитать полностью до discovery call. |
| **Четверг, неделя 3 (утро, 09:30–10:30 CET)** | **Live discovery session** — ваша squad проводит 60-минутный симулированный client discovery call (coach играет stakeholder; все 10 squads работают параллельно) |
| **Четверг, неделя 3 (день/после обеда)** | Работа над спецификацией на основе того, что вы узнали в discovery |
| **Четверг, неделя 3 (EOD, до 23:59 CET)** | **Отправить interim engagement design** вашему squad lead: все, что вы успели набросать по Deliverables #1 (problem framing), #2 (intake & scope), #3 (architecture + ADRs). Черновик допустим. **Не оценивается** — это входные данные для вашего Friday-morning client feedback. |
| **Пятница, неделя 3 (09:00 CET)** | **Получить персонализированный client feedback** — email от Marcus Reyes (CEO) с pushback по вашему interim design: давление по срокам, pushback по scope/architecture, stakeholder или operational complication. Pushback адаптирован к вашей работе, это не generic memo. |
| **Пятница, неделя 3 (09:00–13:30)** | **Untimed preparation window.** Обработать pushback от Marcus. Спланировать, как встроить ответ в Deliverable #6. Уточнить свое мышление по D#1–D#3. Вы *еще не пишете gate* — это подготовка. |
| **Пятница, неделя 3 (13:30–17:00 CET)** | **Timed Gate 3 exercise (3.5 часа)** — создать все 9 deliverables в экзаменационных условиях. Финально, отполированно, полностью. **Submission closes at 17:00 sharp** (одна markdown-папка). |
| **Пятница, неделя 3 (17:50–19:00 CET)** | **10-minute verbal defense** с coach (5-минутный stagger). Coach проверяет одно architecture decision и одну признанную слабость из вашей submission. Конкретный слот подтверждает ваш coach. |
| **Следующий понедельник (неделя 4)** | Результаты Gate 3 |

**Как на самом деле проходит пятница.** Это место участники чаще всего неверно читают в расписании, поэтому перечитайте дважды:

- **Пятница утром (09:00–13:30) — это подготовка, а не gate.** В 09:00 вы получаете персонализированный pushback memo от Marcus и имеете примерно 4.5 часа, чтобы продумать, как встроить ответ. Вы *еще не пишете* deliverables для Gate 3. Используйте это окно, чтобы внимательно прочитать Marcus, решить, какие pushback points вы признаете с конкретными альтернативами, а где удержите scope, и уточнить D#1–D#3 на основе discovery + pushback evidence.
- **Пятница днем (13:30–17:00) — это timed gate.** Все 9 deliverables — включая финализированные D#1–D#3 (пересмотренные с учетом Marcus), D#4 capability specs, D#5 build-loop response по Cascade fixture, D#6 client-feedback response, D#7 validation plan, D#8 reflection, D#9 self-spec build-loop reflection — создаются в экзаменационных условиях. **Submission closes at 17:00 sharp.** Не EOD. Все, чего нет в package к 17:00, не оценивается.
- **Пятница 17:50–19:00 — verbal defense.** 10 минут на участника с вашим coach (5-минутный stagger). Coach выбирает одно architecture decision и одну слабость из вашей submission и проверяет оба. Coaches проводят defense последовательно для своих 12–15 участников — конкретный слот подтверждает ваш coach.

**Note on the Friday rhythm:** На неделе 3 нет окна для peer cross-review. Engagement simulation идет подряд в четверг–пятницу, и реалистичного слота для cross-squad review без нарушения тайминга симуляции нет. Оценивание Gate 3: self-assessment → coach review → live verbal defense.

## Утренний build-review walkthrough в среду

Утренняя сессия среды — самый важный calibration moment недели 3. Ваш coach показывает полный fixture — спецификацию плюс build output, который (симулированный) builder произвел по ней, — и проводит cohort через диагностику каждого сигнала:

- Это **spec gap** (исправление на вас — revision спецификации)?
- Это **builder misread** (исправление на builder — direct correction)?
- Это **unjustified implementation choice** (collaborative removal request)?
- Это **test/environment issue** (diagnostic fix)?
- Или это **legitimate unknown, который builder корректно surfaced** (acknowledge + revise + confirm)?

Вы увидите диагностику каждой категории вживую, с каноническим response pattern, прежде чем самостоятельно примените тот же прием днем на другом fixture. Утренний fixture среды (Coffee Subscription Credit Handler — coach-led) и дневной fixture (Cascade Public Libraries Hold Queue — solo) намеренно относятся к разным проблемам и доменам, чтобы walkthrough не раскрывал дневное упражнение. Дневной fixture публикуется в конце утренней сессии в `W3D3-BuildLoop-Exercise.md`.

### Required preparation before Wednesday 09:00 CET

Walkthrough не обучает taxonomy с нуля. Он демонстрирует ее применение. До сессии обязательны три вещи — участники, которые придут без них, не смогут следовать за темпом занятия.

1. **Прочитать `../Reference/spec-ambiguity-vs-builder-mistakes.md` от начала до конца**, включая FDE Response Protocol (tone, format и category для каждого response type). Это словарь, которым coach пользуется на протяжении всей сессии.
2. **Проверить собственную Week 2 или Week 3 draft spec минимум на одно требование, которое кажется вам неоднозначным.** Принести личную заметку в одно предложение: какое требование, почему оно кажется неоднозначным, как builder может его неверно прочитать. Не сдается — цель в том, чтобы подготовить вас распознавать ambiguity в собственной работе, а не только в walkthrough fixture.
3. **Отправить one-line classification prediction в critique pool до 09:00 CET:** завершить предложение *"The hardest part of build-loop diagnosis for me will be ___."* Это позволяет coach сместить акценты сессии к заявленным weak points cohort. Non-submission is flagged but not blocking.

## Thursday live discovery session

В четверг утром все 10 squads параллельно проводят 60-минутную simulated client discovery session. Coach (или назначенный squad lead) играет named stakeholder из engagement scenario. Вы задаете discovery questions; они отвечают частично точно, частично расплывчато, частично противоречиво. Ваша задача — извлечь то, что нужно для проектирования правильного решения, и заметить, когда вам говорят что-то, что не сходится.

Это единственный момент недели 3, когда вы напрямую отрабатываете навык, который дополнительно проверяется в Week 4 Monday discovery rehearsal и Week 5 capstone defense.

## Gate 3 — что вы сдаете

Полный release packet — scenario, deliverables, timing, verbal defense format — находится в `Gate3-Participant-Pack.md`, который открывается в четверг в 09:00 CET. Краткое содержание ниже заранее показывает, что вас ждет, чтобы вы могли планировать подготовку в понедельник и вторник; **после публикации именно pack является canonical reference.**

Сценарий — healthcare staffing agency (**MedFlex**, 200 сотрудников), которая хочет "10x the business without 10x-ing the coordinators." CEO нетерпелив и уже видел два провалившихся AI projects (chatbot и recommendation engine, которым никто не пользовался). Он хочет результатов за 8 недель.

В пятницу днем у вас есть **3.5 часа**, чтобы создать **9 deliverables**:

1. **Problem framing & success metrics** — что действительно сломано, и как выглядит успех для MedFlex, hospitals и nurses? Измеримо.
2. **Engagement intake & scope** — business context, stakeholder map, constraints, risks, MVP scope, что **вне scope** и почему
3. **Agentic solution architecture** — какие части workflow становятся agentic и на каком delegation level? Включить **минимум 2 ADRs** с trade-off analysis
4. **Две production-grade capability specifications** — достаточно точные, чтобы Claude Code мог строить по ним; shared entities согласованы между обеими
5. **Build-loop response memo** — ссылается на Wednesday Cascade Public Libraries fixture, который вы диагностировали ранее на неделе (другой домен, чем MedFlex; тот же diagnostic move). Что build сделал неверно, что ваша spec оставила неясным, что нужно изменить?
6. **Client feedback response** — CEO pushed back по scope и timeline в течение недели; как вы профессионально отвечаете?
7. **Validation plan** — как вы понимаете, что agentic system работает? Что вы тестируете перед production?
8. **Reflection document** — что бы вы сделали иначе? Что вы узнали о собственном процессе?
9. **Self-spec build-loop reflection (1 page)** — взять одну из двух capability specs из Deliverable #4, прогнать ее через Claude Code в экзаменационных условиях и сдать 1-page reflection о том, что он построил, что спросил и что вы изменили бы в spec. **Оценивается честность диагностики, а не корректность кода**: spec, которая дала сломанный build, но была честно диагностирована, получает больше, чем spec, которая случайно дала рабочий код.

**Когда над чем работать.**

- **Среда днем (solo build-loop fixture):** Cascade Public Libraries Hold Queue fixture диагностирован и отправлен squad lead. Это *не* Gate 3 deliverable, но содержание войдет в **D#5**, когда вы будете писать его в пятницу.
- **Четверг утром (09:30–10:30, discovery role-play):** сбор входных данных для **D#1**, **D#2**, **D#3**. Еще без writing.
- **Четверг днем:** rough drafts **D#1** (problem framing), **D#2** (intake & scope), **D#3** (architecture + ADRs), на основе discovery + scenario pack.
- **Четверг 23:59 — interim submission:** rough drafts **D#1**, **D#2**, **D#3** отправляются squad lead. Не оценивается. Это input для overnight Marcus pushback generator.
- **Пятница 09:00–13:30 — untimed preparation:** прочитать персонализированный pushback от Marcus. Уточнить мышление по **D#1**/**D#3** с учетом pushback. Спланировать стратегию ответа в **D#6**: какие pushback points вы признаете с конкретными альтернативами, где удержите scope, где нужен re-frame. В этом окне ни один deliverable не финализируется.
- **Пятница 13:30–17:00 — timed gate (3.5h):** финализировать все. Пересмотреть **D#1–D#3** с учетом Marcus и более ясного мышления дня. Создать **D#4** (две capability specs — самый тяжелый deliverable; ожидайте, что он займет наибольшую часть 3.5h). Написать **D#5** (build-loop response memo по вашей Wednesday Cascade diagnosis). Написать **D#6** (client feedback response, конкретно отвечая на каждый Marcus pushback point). Создать **D#7** (validation plan), **D#8** (reflection), **D#9** (self-spec build-loop reflection — взять ОДНУ из двух D#4 specs, прогнать через Claude Code в экзаменационных условиях, написать 1-page reflection о том, что он построил и что вы изменили бы).
- **Пятница 17:00 — submission cutoff:** одна markdown-папка, содержащая все 9 deliverables.

После submission у вас будет **10-minute verbal defense**. Coach выбирает одно architecture decision и одну слабость в вашей работе и просит вас защитить решение через trade-off reasoning и честно признать слабость. Coaches также проверяют: *"The CEO's two failed AI projects — how is yours different?"* и *"What kills this in production?"*

Детальная scoring rubric хранится у вашего coach и не раскрывается участникам начиная с недели 3 — см. объяснение в §7 `Gate3-Participant-Pack.md`.

## На что смотрят coaches

- Ваше решение **действительно AI-native** — agents являются механизмом, а не ярлыком feature поверх традиционного matching algorithm
- Ваша **build-loop diagnosis корректна** — вы точно классифицируете signals и пишете правильный corrective response в правильном tone для каждой категории
- Ваш **problem framing решает реальную проблему**, а не stated request. *"10x without 10x-ing"* — это не technical requirement; разберитесь, чего это на самом деле требует от architecture.
- Ваша **Self-spec build-loop reflection честная.** Spec, которая дала broken build, но была точно и честно диагностирована, получает больше, чем spec, которая случайно дала working code. Coaches читают этот deliverable ради diagnosis quality, а не correctness build output.
- Ваш **client feedback response удерживает границу без отчуждения клиента.** CEO будет давить на scope и timeline; caving и stonewalling — обе failure modes.
- Ваши **specifications enable near-autonomous build.** AI coding agent не должен угадывать intent. Там, где ambiguity неизбежна, spec называет ее assumption с confidence level.

## Типичные failure modes недели 3, которых нужно избегать

- **AI-as-a-feature on a traditional matching algorithm.** Ваша architecture — это deterministic matcher с LLM call, посыпанным сверху. Coaches спросят: *"Show me the agent decision in your design — the specific point where reasoning over context determines an outcome that a rule-based system couldn't reach."*
- **Build-loop diagnostic stops at first impression.** Большинство пропущенных classifications возникают из-за того, что участник называет surface signal (например, "the test is wrong"), не читая spec рядом с code (например, test отражает реальный gap в expiry semantics спецификации). Walkthrough в среду специально построен, чтобы показать эту second-order failure mode.
- **Client feedback is appeased, not addressed.** "Yes CEO, we'll deliver in 6 weeks" — это не response, а capitulation, которая ломается на неделе 4. Gate 3 вознаграждает scope discipline и honest replanning, а не optimism.
- **Self-spec reflection defends the spec instead of diagnosing it.** Reflection, где сказано "Claude Code mostly got it right, just needs minor polish", когда Claude Code явно промахнулся, читается как bluffing. Честная диагностика ("Claude Code built X because my spec failed to distinguish Y from Z; I'd add a worked example for case A") оценивается выше, чем defensive reading.
- **No ADR trade-off analysis.** ADRs, которые читаются как justifications ("We chose X because it is the right choice") без alternatives considered, consequences каждого варианта и объяснения, почему decision может быть пересмотрено позднее, воспринимаются как decision theatre.

## Week 3 Suggested Resource Library

Это starting points, а не assignments. Используйте их в зависимости от того, что нужно для достижения цели недели.

**Build-Loop & Spec Quality:**
- Production spec checklist — `../Reference/production-spec-checklist.md`
- Spec ambiguity vs builder mistakes — `../Reference/spec-ambiguity-vs-builder-mistakes.md` *(прочитать от начала до конца до среды)*
- Kent Beck: Augmented Coding — https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes

**Architecture Decisions:**
- ADR overview and templates — https://adr.github.io/
- ADR examples — https://github.com/joelparkerhenderson/architecture-decision-record
- AWS: ADR Best Practices — https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/

**AI Governance (as it affects FDE decisions):**
- NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework
- Microsoft: Responsible AI Principles — https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/
- Google: Responsible AI Practices — https://ai.google/responsibility/responsible-ai-practices/

**Specification craft (in-folder):**
- Integration spec template — `../Reference/integration-spec-template.md`
- Discovery questioning patterns — `../Reference/discovery-questioning-patterns.md` *(перенесено с недели 2; перечитать перед Thursday discovery session)*

**Carried forward from Week 2:**
- ATX framework references (`references/atx-*.md`) — ваша Cognitive Load Map и Delegation Matrix work в Gate 3 все еще использует ATX vocabulary, хотя Gate 3 является engagement-led, а не ATX-led
