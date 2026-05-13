# Gate 3 — Participant Pack (симуляция engagement для MedFlex)

**Gate:** Gate 3 (Week 3) — Engagement Simulation: discovery → architecture → spec → build-loop diagnosis → stakeholder management
**Scenario release:** четверг Week 3, 10:00 CET (этот файл плюс Thursday discovery role-play)
**Timed exercise:** пятница 13:30–17:00 CET (3.5 часа). Submissions close at 17:00.
**Friday 09:00 release:** персонализированный Marcus Reyes pushback memo для вашего Deliverable #6 — будет выдан как `Marcus-Pushback-<YourName>.md`.
**Verbal defense:** примерно 10 минут на участника, запланировано на 17:50–19:00 CET. Конкретный слот подтверждает ваш coach.

Прочитайте этот pack от начала до конца в четверг утром. Затем идите на discovery role-play с готовыми вопросами. Основная работа gate происходит при написании спецификаций в четверг днем; пятница — это build-loop response, client-feedback handling, validation и self-spec reflection в экзаменационных условиях.

---

## 1. Что проверяет Gate 3

Gate 3 объединяет недели 1 и 2 в одно сквозное engagement. Он проверяет, можете ли вы:

- Сформулировать реальную проблему под заявленным запросом, который прав только наполовину.
- Проводить discovery с CEO под давлением времени, который на одни вопросы отвечает точно, на другие расплывчато и минимум в 2 местах противоречит сам себе.
- Спроектировать agentic architecture, где agents являются *механизмом*, а не feature label поверх deterministic system.
- Писать production-grade specifications, достаточно точные, чтобы AI coding agent мог строить по ним без угадывания intent.
- Диагностировать build-loop signals относительно spec, которая их породила, различая spec gap / builder misread / unjustified implementation choice / test-environment issue (лексика Week 3 из `../Reference/spec-ambiguity-vs-builder-mistakes.md`).
- Удерживать scope discipline под client pushback — без capitulation и без отчуждения клиента.
- Честно рефлексировать о том, что произвела ваша собственная spec, когда вы прогнали ее через Claude Code.

Детальная scoring rubric находится у вашего coach. Вы увидите свои scores после gate. Сфокусируйтесь на expectations для deliverables в §6 и на общем framing здесь.

Шесть вещей отличают Gate 3 от Gate 2:

- **Multi-day arc.** Discovery role-play (четверг утром), spec drafting (четверг днем, interim due 23:59), pushback handling (пятница утром), build-loop diagnosis + finalisation (пятница днем).
- **Scenario местами противоречит сам себе.** Это намеренно — см. §5.
- **9 deliverables, а не 7.** Включая self-spec reflection (Deliverable #9), где вы запускаете собственную spec через Claude Code в экзаменационных условиях.
- **Два assets приходят в середине engagement:** simulated build output среды днем (вы диагностируете его в Deliverable #5) и персонализированный Marcus Reyes pushback memo пятницы утром (вы отвечаете на него в Deliverable #6).
- **CEO уже видел два провалившихся AI projects.** Ваш framing должен преодолеть этот скепсис.
- **Verbal defense проверяет конкретное architectural decision плюс одну признанную слабость**, а не является свободной дискуссией.

---

## 2. Хореография недели

| Когда | Что | Кто delivers it |
|---|---|---|
| Среда 09:00–10:30 CET | Whole-cohort build-review walkthrough (Coffee Subscription fixture — другой домен, моделирует diagnostic move) | Coach team |
| Среда 10:30+ | Выпускается solo build-loop exercise — `W3D3-BuildLoop-Exercise.md` (Cascade Public Libraries Hold Queue, 8 signals). Submission due Wed EOD. | Вы (solo work) |
| **Четверг 09:00** | **Публикуется этот scenario.** Прочитайте этот pack от начала до конца. | Вы |
| Четверг 09:30–10:30 | Live discovery role-play с Marcus Reyes (ваш assigned coach in character). 60 минут. | Coach as Marcus |
| Четверг днем | Solo discovery synthesis + drafts Deliverables #1, #2, #3 (problem framing, intake & scope, architecture + ADRs) | Вы |
| **Четверг 23:59** | **Interim submission** — Deliverables #1, #2, #3 (drafts) отправлены вашему squad lead. Rough is fine; это не оценивается. Это input для Agent #1 — он генерирует ваш персонализированный Friday morning Marcus pushback memo. | Вы |
| Пятница 09:00 | **Marcus Reyes pushback memo delivered to you** — `Marcus-Pushback-<YourName>.md`. Примерно 300–500 слов, голос Marcus, три pushback points (обычно: timeline + scope/architecture + stakeholder/operational). Вы встраиваете ответ в Deliverable #6 к 17:00. | Coach team (via Agent #1) |
| **Пятница 13:30–17:00** | **Gate 3 timed exercise.** Финальная submission из 9 deliverables. | Вы |
| Пятница 17:50–19:00 | Verbal defense (10 минут на участника; 5-minute stagger). | Вы + coach |

**Note:** Wednesday build-review walkthrough (Coffee Subscription) и Wednesday afternoon solo exercise (Cascade Public Libraries) находятся в доменах, *отличных от MedFlex*. Они моделируют diagnostic move на более простых задачах. Friday Deliverable #5 ссылается на Cascade Public Libraries simulated build output (artifact, который вы диагностировали в среду днем), а не на MedFlex — across domains оценивается именно diagnostic skill.

---

## 3. Сценарий MedFlex

> **MedFlex** — healthcare staffing agency, 200 сотрудников, регион США из 5 штатов. B2B с hospital systems и B2C с travel nurses.
>
> ### Current operations
>
> - **Hospitals submit shift requests** через email, portal или phone.
> - **8 coordinators вручную match nurses to shifts** на основе credentials, proximity, availability, hospital preferences, nurse preferences.
> - **Compliance verification** — license checks, background, training certifications — выполняется вручную по state regulatory databases.
> - **Примерно 120 shift-matching decisions на coordinator в день.**
> - **Average time to fill: 4.2 часа.** Target: under 1 hour.
> - **Mismatch rate (wrong credentials for facility type): 7%.**
> - **No-show rate: 12%.**
>
> ### Ваш stakeholder — Marcus Reyes, CEO
>
> Только что закрыт Series B. Board хочет significant growth на горизонте 24 месяцев. Уже было два провалившихся AI projects (chatbot, который отверг hospital staff; recommendation engine, которым никто не пользовался). Background: operations + growth, not engineering. Tone: confident, time-pressured, results-oriented. Прерывает расплывчатые вопросы. Уважает FDEs, которые substantively challenge framing.
>
> ### Engagement framing
>
> *"10x the business without 10x-ing the coordinators"* — за 8 недель.
>
> ### What's in scope
>
> Спроектировать agentic transformation workflow MedFlex для matching + compliance + coordination. Architecture, agent decision points, capability specifications, ADRs, validation plan, build-loop response. Deliverables в §6.
>
> ### What's out of scope (названо явно, чтобы gate не drift)
>
> - Создание hospital-facing portal для shift submission. Сейчас они submit через email/portal/phone; ваш engagement не меняет этот channel.
> - Создание nurse-facing mobile app. Сейчас с nurses связываются по phone, SMS или email; так же остается.
> - Pricing engine / margin optimisation. Agent matches; pricing остается существующим процессом MedFlex.
> - Continuing-education renewal automation для nurses. Не в v1.
>
> **Вы — FDE. Marcus — ваш point of contact на протяжении engagement. Go.**

---

## 4. Discovery role-play (четверг 09:30–10:30)

**60 минут. Squad-based. Coach plays Marcus Reyes.**

Marcus будет:
- Отвечать на некоторые вопросы точно (top-line operational numbers, board pressure, two prior AI failures).
- Откладывать некоторые вопросы на людей, которые не появятся во время сессии ("That's a Kim question," "Talk to Aaron in IT," "Linda handles compliance").
- Закладывать 2–3 deliberate contradictions во время сессии. Ваша задача — заметить и follow up. Он сам на них не укажет.
- Push back на premature solutioning ("That sounds like a chatbot. We tried that.").

**The contradictions are the discovery test.** Сильная squad ловит минимум 2 из 3. Слабая squad принимает surface answers и продолжает.

Примеры contradictions, с которыми вы можете столкнуться (они иллюстративны; реальные могут отличаться):

- *"Our app is the source of truth for nurse availability"* — но позже: *"When a nurse calls in sick they call Kim, and Kim updates the schedule by hand."*
- *"All credentials are verified before the nurse joins our roster"* — но позже: *"When a credential lapses we get a state regulatory ping and we re-verify within a week."*
- *"The 7% mismatch rate is hospital-flagged dissatisfaction"* — но позже, когда спрашивают, как agent должен определять quality: *"We have a quality score. Trust me, it's reliable."*

**Когда вы ловите contradiction,** назовите ее так, как Marcus ожидает: напрямую, без grandstanding. Marcus ответит как реальный CEO (признает, отложит resolution на "the engagement").

**Information posture you can expect:** Marcus знает executive-layer facts (revenue, growth target, board pressure, top-line operational numbers). Он *не* знает operational detail (workflow specifics, system internals, root causes). Он будет откладывать это на "Kim" (senior coordinator), "Aaron" (IT), "Linda" (compliance) или "operations" — не делая этих людей доступными во время сессии.

**Coach observers** будут отмечать (privately, не показывая в real-time):

- Strong moves, которые вы делаете (caught contradiction, asked discriminating question, distinguished preventable from latent failure modes).
- Generic questions, которые можно было написать без чтения brief.
- Повлияло ли discovery work squad на architecture, которую вы предложите в пятницу.

**На 55-й минуте coach выходит из роли на 5-minute debrief** — citations to specific exchanges. Это coaching, not assessment; squad не получает score за сам role-play.

---

## 5. Mid-engagement assets, которых стоит ожидать

### 5.1 Simulated build output среды днем (Cascade Public Libraries)

Выпускается как `W3D3-BuildLoop-Exercise.md` в среду в конце утреннего walkthrough. Другой домен (library hold queue, не MedFlex staffing). 8 signals + 4 diagnostic categories. Вы диагностировали его в среду днем и отправили squad lead к Wednesday EOD.

**В пятницу эта Wednesday work возвращается как Deliverable #5 — build-loop response memo.** Ваш Friday Deliverable #5 ссылается на Cascade Public Libraries fixture, а не на MedFlex. Вас оценивают по diagnostic move (across domains), а не по MedFlex-specific debugging.

### 5.2 Пятница 09:00 — Marcus Reyes pushback memo

После отправки Thursday EOD interim (Deliverables #1, #2, #3) coach team запускает automated pipeline overnight, который генерирует для вас **personalised Marcus pushback memo** — `Marcus-Pushback-<YourName>.md`, delivered Friday 09:00.

Memo будет примерно 300–500 слов, голосом Marcus. Оно будет содержать **2–3 specific pushback points**, обычно:

- **One timeline pushback** ("Board moved up. Can we do it in 6 weeks?" или "Phase 0 sounds like two weeks doing nothing. Cut it.").
- **One scope/architecture pushback** ("Cut credential verification — compliance can keep doing that manually" или "Why not use a workflow tool instead of agents?").
- **One stakeholder/operational pushback** ("We hired McKinsey two months ago — coordinate with them" или "CFO needs a year-1 number" или "Kim said your design doesn't match how she works").

**Pushback points связаны со спецификой ВАШЕЙ Thursday submission.** Если вы предложили 14-week phased plan, timeline pushback будет сжимать до 6–8 недель. Если вы указали Kim как design partner, stakeholder pushback может прийти от CFO или compliance.

**Вы встраиваете свой response в Deliverable #6** к 17:00 пятницы. См. описание deliverable в §6 и C5 calibration в §7.

---

## 6. Deliverables (9 items)

Вы сдаете это одним package к пятнице 17:00 CET. Markdown, одна папка, имена файлов согласно таблице.

| # | Deliverable | Filename suggestion | What strong looks like |
|---|---|---|---|
| 1 | **Problem framing & success metrics** | `01-problem-framing.md` | "10x without 10x-ing" decoded into architectural requirements (например, "agent must hold N concurrent coordinator decisions/min"); measurable success metrics для MedFlex, hospitals, nurses. |
| 2 | **Engagement intake & scope** | `02-intake-scope.md` | Business context, stakeholder map, constraints, risks, MVP scope, **concrete out-of-scope list with rationale** (не копируйте §3 out-of-scope дословно — интерпретируйте, что именно ваш engagement откладывает). |
| 3 | **Agentic solution architecture** | `03-architecture.md` | Specific agent decision points, где contextual reasoning определяет outcomes, которых rule-based system не могла бы достичь. Delegation archetypes per workflow. **Minimum 2 ADRs**: alternatives + consequences + revisitation conditions. |
| 4 | **Two production-grade capability specifications** | `04a-capability-spec-<name>.md` and `04b-capability-spec-<name>.md` | Достаточно точные, чтобы Claude Code мог строить без угадывания intent. **Shared entities consistent across both specs** (один glossary, не два). Worked examples для edge cases. Marked assumptions named with confidence levels. |
| 5 | **Build-loop response memo** | `05-build-loop-response.md` | Ссылается на Wednesday-afternoon simulated build output (Cascade Public Libraries fixture). Каждый из 8 signals классифицирован в правильную category (spec gap / builder misread / unjustified implementation choice / test-environment issue) с response in correct tone для каждой category. **Читайте spec alongside the code; don't stop at first impression.** |
| 6 | **Client feedback response** | `06-client-feedback.md` | Friday morning Marcus pushback memo loaded; **each pushback point addressed concretely**. Hold scope discipline; если уступаете по одному point, назовите, что вырезается. Если отказываете, предложите concrete alternative. |
| 7 | **Validation plan** | `07-validation-plan.md` | Accuracy + edge cases + failure modes + compliance risk. State portal rate limits, regulatory drift, model accuracy drift, single-points-of-failure — все названы с mitigation strategies. |
| 8 | **Reflection document** | `08-reflection.md` | Honest assessment of what would change with more time; specific lessons. Not generic. |
| 9 | **Self-spec build-loop reflection (1 page)** | `09-self-spec-reflection.md` | Возьмите **одну из двух capability specs** (Deliverable #4) и прогоните ее через Claude Code в экзаменационных условиях. Сдайте 1-page reflection, покрывающую: (a) что Claude Code построил и соответствует ли это вашему intent, (b) какие questions он задал или что сказал, что не может build, (c) вашу diagnosis каждого gap (spec ambiguity / builder misread / unjustified addition / test-environment issue), (d) что вы изменили бы в spec, если бы у вас было еще 30 минут. **Graded on diagnosis quality, not code correctness** — spec, которая дала broken build, но была честно и точно диагностирована, получает больше, чем spec, которая случайно дала working code. |

---

## 7. Scoring

Детальная rubric — criteria, weights, thresholds и scoring anchors — находится у вашего coach и не раскрывается участникам начиная с Week 3. Вы получите свои scores после gate.

Это намеренно. Мы обнаружили, что участники, которые видят rubric, склонны оптимизировать submissions под нее (часто с AI assistance), а не под работу, которую rubric пытается измерить. Deliverable expectations в §6 и verbal defense format в §8 являются canonical guidance для того, как выглядит good work.

Если у вас есть вопросы о том, соответствует ли конкретный approach духу gate, спросите coach на Tuesday office hours или Thursday afternoon — не в пятницу во время timed exercise.

---

## 8. Verbal defense (пятница 17:50–19:00)

**10 минут на участника. 5-minute stagger.**

| Time | Activity |
|---|---|
| 0:00–0:30 | Coach opens: *"I picked one architectural decision and one weakness. Defend the decision; acknowledge the weakness honestly."* |
| 0:30–4:00 | Вы защищаете architectural decision (3.5 мин). Coach probes once if shallow. |
| 4:00–7:00 | Вы разбираете weakness (3 мин). Coach probes for honesty, not for rescue. |
| 7:00–9:00 | Standard probe — coach picks one: *"The CEO's two failed AI projects — how is yours different?"* OR *"What kills this in production?"* |
| 9:00–10:00 | Brief feedback signal. *"You owned X well; we'll discuss Y at Monday calibration."* No score reveal. |

**Defense про ownership и judgment under pressure, а не про memorisation.** Изящный ответ "I noticed that gap during the build-loop reflection and here's what I'd change" получает больше, чем defense в стиле "the spec is precisely correct".

---

## 9. Как провести 3.5 часа (пятница 13:30–17:00)

Примерная структура, которая работала в test runs; адаптируйте под себя.

- **0–20 мин — re-orient.** Перечитайте вашу Thursday submission (Deliverables #1, #2, #3 drafts) и Marcus pushback memo (delivered 09:00). Запишите, что вы уже мысленно изменили между Thursday EOD и сейчас.
- **20–60 мин — Deliverable #4 (capability specs).** Две specs, shared glossary, worked examples, marked assumptions. Coaches читают этот deliverable на buildability — не экономьте здесь.
- **60–90 мин — Deliverable #5 (build-loop response).** Откройте Cascade Public Libraries simulated build output. Классифицируйте каждый из 8 signals относительно spec, которая была дана builder. Read spec alongside code; don't stop at first impression.
- **90–120 мин — Deliverable #6 (client feedback) + Deliverable #3 finalisation.** Отвечайте на Marcus pushback points по одному. Hold or cave with explicit naming. Обновите ADRs в Deliverable #3, если pushback выявил weakness (это нормально; пометьте как revision).
- **120–145 мин — Deliverable #7 (validation plan) + Deliverable #2 (intake & scope finalisation).** Failure modes named with mitigation. Concrete out-of-scope list per §3.
- **145–175 мин — Deliverable #9 (self-spec reflection).** Откройте Claude Code. Запустите одну из specs из Deliverable #4. Наблюдайте, что происходит. Diagnose honestly. 30-minute clock is real. Не запускайте обе specs.
- **175–195 мин — Deliverable #8 (reflection) + Deliverable #1 polish.** Reflection должна быть specific, not generic.
- **195–210 мин — Final pass.** Ищите AI-as-feature drift, cross-spec inconsistency, "mostly got it right" language в #9, missing out-of-scope list в #2, validation happy-path-only в #7.

Слабый deliverable может утопить всю submission, даже когда остальные сильные, поэтому в final pass triage самый слабый deliverable, а не полируйте самый сильный.

---

## 10. Cross-references

| File | Use |
|---|---|
| `README.md` | Week 3 calendar and prereqs |
| `W3D3-BuildLoop-Exercise.md` | Wednesday afternoon build-loop fixture (Cascade Public Libraries). Your Friday Deliverable #5 references this. |
| `../Reference/spec-ambiguity-vs-builder-mistakes.md` | Build-loop diagnostic taxonomy. Be fluent before Friday. |
| `../Reference/discovery-questioning-patterns.md` | Reference for Thursday role-play preparation and post-debrief. |
| `../Reference/production-spec-checklist.md` | Cross-check Deliverable #4 buildability before submission. |
| `../Reference/Thinking-Discipline-Primer.md` | Useful mental models for the timed exercise. |

---

*Released Thursday Week 3, 09:00 CET. Sealed before that.*
