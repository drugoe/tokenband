# TokenBand 0.6.30

Experimental · revision 20261229.1 · MIT.

- Chief manager titles begin with ⭐, even when there is only one manager. Other active managers keep 🧑‍💼.
- A waiting status follows as the second icon, as in `⭐ 🙋 8 / Inbox`. Text role labels are no longer used.
- Sprint numbers and authority remain unchanged.

Экспериментальная версия · ревизия 20261229.1 · MIT.

- Заголовок главного менеджера начинается с ⭐, даже если он единственный. У остальных активных менеджеров остаётся 🧑‍💼.
- Статус ожидания идёт вторым значком, как в `⭐ 🙋 8 / Вход`. Текстовые метки роли больше не нужны.
- Номера спринтов и полномочия сохраняются.

[Download ZIP / Скачать ZIP](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.30-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.30.md)

SHA-256 `b7b72d735288feae7cb3393b4d1352c82988e833749ea72dafbe97540c1d6f70`

# TokenBand 0.6.29 — experimental

5 December / декабря 2026 · revision / ревизия **20261205.1**.

[Download / Скачать ZIP](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.29-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.29.md)

SHA-256 `908c5e933a75872a4dd84bb269adadd84373b7776d01e937f36f188ed6eb1c9b` · 34 package files / 34 файла пакета.

- Substantive task execution and its result belong in the bound task chat. READY or a delivery acknowledgement alone does not establish execution.
- The manager retains checks, review and integration. Existing valid scope and permissions carry forward; already authorized work needs no repeated start request.

- Содержательное выполнение задачи и её результат относятся к привязанному чату задачи. READY или подтверждение доставки сами по себе не подтверждают выполнение.
- Проверки, ревью и интеграция остаются у менеджера. Действующие область и разрешения сохраняются; уже разрешённая работа не требует повторной просьбы о старте.

# TokenBand 0.6.28 — experimental / экспериментальный выпуск

Cumulative release / Накопленный выпуск · 4 December 2026 / 4 декабря 2026 года · revision / ревизия **20261204.1**.

[Download / Скачать](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.28-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.28.md)

SHA-256 `db44d951e5201fbd5eaab2c7c52b636c7e7009e05a4c5b0e17a90aa6d2e3b0ea` · 34 package files / 34 файла пакета.

**English**

- Native Codex routing uses ordinary command availability, without executable-content inspection, executable hash/provenance verification or runtime version/filename pinning. Typed, thread-matched read-state handling keeps read position advisory; integrity controls, permissions, Stop, UNKNOWN and non-replay remain.
- UI work can route to available design skills by capability within brand/tokens and narrow scope; selection grants no installation, payment or publication permission. The optional common project chat is discussion/proposal-only and grants no execution authority.
- Each common-origin task and current scope requires explicit human authorization before execution allocation/launch; valid same-scope approval may be reused. The withdrawn, never-public 0.6.26 naming rule remains absent.

TokenBand remains an experimental, MIT-licensed instruction package for AI agents with existing host requirements and proof limits. Verification is bounded to Linux/Codex; it does not establish GUI, Windows or every host/model.

**Русский**

- Нативный маршрут Codex использует обычную доступность команды без инспекции содержимого исполняемого файла, проверки его хеша/происхождения или фиксации версии среды и имени файла. Проверка структуры и типов read-state со сверкой треда сохраняет информационный смысл позиции чтения; контроль целостности, разрешения, Stop, UNKNOWN и запрет повтора сохраняются.
- Работа над UI может направляться доступным дизайн-скиллам по возможностям, с учётом бренда, токенов и узкого объёма; выбор не даёт разрешений на установку, оплату или публикацию. Необязательный общий чат проекта служит только для обсуждений и предложений и не расширяет полномочия на исполнение.
- Для каждой задачи из общего чата и её текущего объёма до выделения или запуска исполнения требуется явное разрешение человека; действующее разрешение того же объёма можно использовать повторно. Отозванное правило имён из никогда не публиковавшегося 0.6.26 отсутствует.

TokenBand остаётся экспериментальным пакетом инструкций для ИИ-агентов под лицензией MIT; прежние требования к среде и границы проверок сохраняются. Проверки ограничены Linux/Codex и не подтверждают GUI, Windows или все среды и модели.

# TokenBand 0.6.23 — experimental

Cumulative release / Накопленный выпуск · 30 November / ноября 2026 · revision / ревизия **20261130.2**.

[Download / Скачать tokenband-0.6.23-skill.zip](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.23-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.23.md)

SHA-256 `7a255efa17852172e69740fe75f1d7e12fec42310b10c393475a44e80ea7f480` · 34 package files.

**English**

- Tasks closed without success by an authorized final decision use ❎; accepted success remains ✅. Managed-task archive display stays ❎, and ordinary and manager archive display stays ☑️. Archive disposition and task outcome remain separate; temporary Stop, pause, wait and UNKNOWN are not final closure.
- A verified direct human command to change durable project rules or project/external data in an eligible unbound project chat triggers task intake before the first dependent mutation: establish a unique canonical task entry and its exact acting chat through an authorized writer. Explicit manager-side handoff remains a separate sufficient intake path. Intake grants no new permissions; Stop, UNKNOWN and non-replay rules remain in force.

These are instruction updates accumulated since 0.6.21 (including 0.6.22). Bundled Python and native code are unchanged. The release remains experimental; existing host requirements and proof limits still apply.

**Русский**

- При разрешённом окончательном закрытии задачи без успеха используется ❎; принятый успешный результат по-прежнему обозначается ✅. Архивные задачи сохраняют ❎, обычные чаты и менеджеры — ☑️. Архив и результат задачи учитываются отдельно; временный Stop, пауза, ожидание и UNKNOWN не означают окончательного закрытия.
- Подтверждённая прямая команда человека изменить постоянные правила проекта или проектные/внешние данные в подходящем непривязанном чате проекта запускает учёт задачи до первого зависимого изменения: уполномоченный участник сохраняет единственную каноническую запись задачи и точную привязку рабочего чата. Явная передача существующего чата через менеджера остаётся отдельным достаточным основанием. Учёт задачи не расширяет разрешения; правила Stop, UNKNOWN и запрет повтора неизвестных операций сохраняются.

Это накопленные изменения инструкций после 0.6.21, включая 0.6.22. Встроенный Python-код и нативные модули не изменены. Версия остаётся экспериментальной; требования к среде и прежние границы проверок сохраняются.

# TokenBand 0.6.21 — experimental

[Download / Скачать tokenband-0.6.21-skill.zip](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.21-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.21.md)

SHA-256 `3614559fdf3401870e6b942e531b5064a3240998f9417e76f1f95c0fc955a440` · 34 package files.

- Windows TODO updates preserve the existing owner, group and access rules when the staged replacement can reproduce them. An unsupported security descriptor or an unverifiable update leaves a reported blocker.
- Managed chats refresh the current start and title rules when beginning or resuming an authorized phase. A returning manager rechecks the current appointment before acting.
- Ordinary and unmanaged conversations use 💬 on their first eligible turn. Archived managed tasks use ❎, and unarchiving restores the icon for the verified task state.
- After accepting the assigned task result, the manager records and tracks any authorized external follow-up. Work that needs the external result stays gated. An actual dependency on the manager uses 💤. For tasks, an old ⏳ is recognized during title reconciliation. A manager can still use ⏳ for its own blocking external wait.

- При замене TODO на Windows сохраняются владелец, группа и правила доступа файла, если их можно воспроизвести и проверить. При неподдерживаемых параметрах безопасности или невозможности проверки обновление останавливается с указанием причины.
- При разрешённом старте или возобновлении чат задачи сверяется с актуальными правилами запуска и заголовков. Менеджер, вернувшийся после передачи дел, проверяет своё текущее назначение.
- Обычные и неподчинённые чаты получают 💬 при первом подходящем ходе. Архивные задачи получают ❎. При возврате из архива ставится значок подтверждённого состояния задачи.
- После приёмки порученного результата менеджер фиксирует и ведёт разрешённую внешнюю проверку. Зависимые работы ждут подтверждения результата. Если задаче нужен результат от менеджера, она показывает 💤. Старый ⏳ у задачи распознаётся при сверке заголовка, а менеджер по-прежнему может использовать ⏳ для собственного блокирующего ожидания.

# TokenBand 0.6.20 — experimental

Cumulative release, revision **20261128.4**. / Накопленный выпуск, ревизия **20261128.4**.

[Download / Скачать tokenband-0.6.20-skill.zip](https://github.com/drugoe/tokenband/raw/refs/heads/main/tokenband-0.6.20-skill.zip) · [Release notes / Описание выпуска](docs/releases/0.6.20.md)  
SHA-256: `7f565174b551e551b7f82306ec323872825edd82782175087bed1bbb270cca25`  
Archive / Архив: 34 entries under `tokenband/` / 34 элемента в `tokenband/`.

**English**

- Combines the 0.6.17–0.6.20 instruction updates. Managers check state and continue useful authorized work only in actual working turns, with finite observation, result intake, applicable independent gates and ready successors. No periodic manager schedule, self-wakeup, timer, daemon, endless polling or acknowledgement loop is created; editing instructions does not delete an existing timer.
- Active standalone work displays `0`, standalone task titles retain full `0.<task>` numbers, and historical `00` stays distinct. Each managed chat applies its confirmed own icon in an authorized turn. A readiness initializer is not a work grant, and author DONE is not acceptance.
- `⭐` immediately before `MANAGER` marks only the verified chief among several active managers. `✅` means accepted success. `☑️` means authorized terminal closure without success or a separate explicit archive display; it proves neither acceptance nor a host archive action. Temporary Stop, pause, wait and UNKNOWN are not terminal.
- An active manager always keeps leading `🧑‍💼`; its own blocking wait follows as a second icon before any applicable archive `☑️`, for example `🧑‍💼 💤 0,00,8 / ⭐ MANAGER — Description`. Actual blocking waits use `🙋` for a human, `💤` for another chat or delegated model, and `⏳` for tool/network-only waits, in that precedence; useful non-blocking work continues. The own-wait icon hides any subordinate-question segment without resolving its recorded reason, and task-chat state and wait icons are unchanged. Stop, the 900-second recovery boundary, owners, actual denials, UNKNOWN and non-replay protections remain.
- Bundled worker, native and Python code and runtime requirements are unchanged from 0.6.16. Existing host limitations apply; no separate intermediate-version downloads are introduced.

**Русский**

- Объединены изменения инструкций 0.6.17–0.6.20. Менеджер проверяет состояние и продолжает полезную разрешённую работу только в фактических рабочих ходах: конечное наблюдение, приём результата, применимые независимые проверки и готовые следующие задачи. Периодическое расписание менеджера, самопробуждение, таймер, демон, бесконечный опрос и цикл подтверждений не создаются; изменение инструкций не удаляет существующий таймер.
- Активная автономная работа отображается как `0`, заголовки автономных задач сохраняют полные номера `0.<task>`, а историческое `00` остаётся отдельным. Каждый управляемый чат применяет подтверждённую собственную иконку в разрешённом ходе. Инициализатор готовности не является разрешением на работу, а DONE автора не равен приёмке.
- `⭐` непосредственно перед `MANAGER` обозначает только подтверждённого главного менеджера среди нескольких активных. `✅` означает принятый успешный результат. `☑️` — согласованное окончательное закрытие без успеха либо отдельное явное архивное отображение; иконка не доказывает ни приёмку, ни архивное действие приложения. Временный Stop, пауза, ожидание и UNKNOWN не являются окончательным закрытием.
- Активный менеджер всегда сохраняет ведущий `🧑‍💼`; его собственное блокирующее ожидание следует второй иконкой перед любым применимым архивным `☑️`, например `🧑‍💼 💤 0,00,8 / ⭐ MANAGER — Описание`. Фактическое блокирующее ожидание обозначается `🙋` для человека, `💤` для другого чата или делегированной модели и `⏳` для ожидания только инструмента или сети, с таким приоритетом; полезная неблокирующая работа продолжается. Иконка собственного ожидания скрывает сегмент подчинённого вопроса, но не удаляет и не разрешает записанную причину этого вопроса; иконки состояния и ожидания чатов задач не меняются. Stop, граница восстановления 900 секунд, владельцы, фактические отказы, UNKNOWN и защита от повторного выполнения сохраняются.
- Bundled worker, native-модули и Python-код, а также требования к runtime не изменились относительно 0.6.16. Прежние ограничения среды сохраняются; отдельные загрузки промежуточных версий не вводятся.

# TokenBand 0.6.16 — experimental

Выпуск от 27 ноября 2026 года, ревизия 20261127.2.

- ❌ отмечает отмену человеком, 🚫 — согласованную отмену задачи по подтверждённой причине.
- Чат задачи сам отмечает разрешённый старт с ⚙️. Передача существующего чата сохраняет его ID и историю.
- Ожидание ответа видно по номеру задачи в заголовке менеджера. Значки 👑, 🧑‍💼 и 👤 отражают роль менеджера.

[Описание выпуска](docs/releases/0.6.16.md)

# TokenBand 0.6.15 — experimental

Выпуск от 27 ноября 2026 года, ревизия 20261127.1.

- Заголовки задач показывают очередь 🟡, подтверждённый старт ⚙️, приёмку ✔️, ожидание решения человека 🙋, зависимость от другой задачи 💤, прочее ожидание ⏳ и паузу ⏸️.
- После приёмки менеджер проверяет разблокированные задачи и подтверждает запуск уже разрешённых работ в том же ходе.
- Команда выпуска требует новую версию при изменении пакета и сохраняет старые ZIP побайтово.

[Описание выпуска](docs/releases/0.6.15.md)

# TokenBand 0.6.14 — experimental

Выпуск от 26 ноября 2026 года, ревизия 20261126.1.

- Значки заголовков показывают очередь 🟡, подтверждённое начало работы ⚙️ и приёмку ✅.
- Переоткрытые задачи ждут запуска с 🟡. Номер, описание и ID чата сохраняются.

Cumulative public update: 0.6.12–0.6.13. Earlier entries describe their original local releases.
Накопленные изменения 0.6.12–0.6.13 публикуются вместе; предыдущие записи описывают свои исходные локальные выпуски.

# TokenBand 0.6.13 — experimental

Локальный выпуск от 21 ноября 2026 года; ревизия 20261121.3.

- Несколько менеджеров одного проекта допускаются по установленным областям работы. Один менеджер также может вести несколько спринтов; обязательная иерархия или отдельный менеджер на каждый спринт не создаются.
- Единый TODO и сквозная нумерация сохраняются. Конкретные task/write/integration owners и сериализация общих изменений исключают конкурирующие назначения; существующие полномочия и UNKNOWN не отменяются.
- Первое принятие свободной области подходящим текущим чатом остаётся автоматическим с собственным точным переименованием. Другой менеджер вне этой области не мешает; пересечение полномочий требует сверки или передачи именно пересекающейся области.
- Заголовок содержит только собственные активные спринты менеджера. Возврат исполнителя и recovery-проверка привязаны к менеджеру и области конкретного задания; частичная передача не лишает прежнего других областей.
- Неполная host-wide выдача не доказывает отсутствие владельца; task-local история не равна назначению на весь проект. Успешное создание дочернего чата не скрывает незавершённый manager intake: ограничение и следующий шаг сообщаются пользователю.
- Изменены инструкции без runtime, registry, CLI, новых defaults/models/config/controls. Пользовательская проверка в реальном проекте отложена и не заявляется как PASS. Установка не переименовывает существующие чаты и не перезагружает активные turns.

# TokenBand 0.6.12 — experimental

Локальный выпуск от 21 ноября 2026 года; ревизия 20261121.1.

- До первого фактического действия по проекту, включая просьбу создать task/discussion chat, требуется определить текущего менеджера и проверить его название. Механический характер создания не отменяет эту проверку.
- При доверенно установленном отсутствии владельца подходящий текущий координирующий чат принимает управление, записывает свой exact ID в существующий TODO и переименовывает себя. Известный менеджер сохраняется и обновляет только собственное название.
- Неполный список чатов, отсутствующее название или недоступная история не доказывают отсутствие владельца. Неопределённость сверяется в ограниченном объёме; независимая разрешённая работа продолжается с честным указанием незавершённого intake.
- Права менеджера, подтверждение названия и видимость в GUI различаются. Сохранены Stop, прежние owners/unknown, handoff и non-replay; исполняемый код, модели, defaults, конфигурации и host controls не менялись. Установка не переименовывает чужие чаты и не перезагружает уже работающие turns.

Cumulative public update: 0.6.7–0.6.11. Earlier entries describe their original local releases.
Накопленные изменения 0.6.7–0.6.11 публикуются вместе; предыдущие записи описывают свои исходные локальные выпуски.

# TokenBand 0.6.11 — experimental

Выпуск от 20 ноября 2026 года; ревизия 20261120.6.

- После не более 900 секунд неопределённости менеджер продолжает уже порученную обратимую локальную работу новым связанным назначением; отдельное включение политики в проекте и подтверждённый terminal/cleanup не требуются.
- Отдельная рабочая копия, сохранение текущих и поздних изменений, сверка и интеграция принадлежат менеджеру. Отсутствие cleanup само по себе не возвращает ожидание или вопрос о риске.
- Опросы, перезапуск и диагностика не начинают новый срок. Реальный прогресс отличается от UNKNOWN; время само не останавливает процесс и не пробуждает неработающий менеджер.
- Сохранены Stop, реальные отказы, исходные разрешения, неизвестные внешние эффекты без replay и независимое review. Рабочая копия при full access не объявляется физической изоляцией.
- Изменены инструкции; исполняемый код, native seals, defaults, конфигурации и host runtimes не менялись. Фактическое применение в уже работающих чатах требует чтения обновлённых правил.

# TokenBand 0.6.10 — experimental

Локальный выпуск от 20 ноября 2026 года; ревизия 20261120.5.

- Добавлено условно подключаемое руководство Kimi Code: актуальные каталоги Skills, полный пакет с supporting files и сохранение исходного workflow state.
- Настройка и правила чатов ведут к этому руководству; загрузка инструкций явно отличается от полноценного native lifecycle.
- Bundled Kimi-native driver не добавлен. Для него остаются открытыми контракт конкретного сервера, соответствие прав, проверка сессий, Stop и cleanup.
- Исполняемый код, native seals, defaults, текущие configs, host runtimes и ключи не изменены. Установки Kimi, запуска сервера, модельных проб, Windows-обновления и GitHub-публикации нет.

# TokenBand 0.6.9 — experimental

Локальный выпуск от 20 ноября 2026 года; ревизия 20261120.4.

- Для уже принятой человеком ограниченной политики явно описано продолжение обратимой локальной работы после подтверждённого terminal при неизвестном cleanup, без повторного согласования того же риска для каждого файла. Сохраняются область политики, исходные разрешения и остаточный риск поздней записи.
- UNKNOWN terminal, известный активный конфликтующий writer, Stop, реальные отказы, непокрытые разрешения и необратимые/внешние эффекты остаются за действующими ограничениями. Поздние результаты и сдвиг базы разбираются отдельно.
- Старое доказательство очистки не считается текущим при новом соединении или ошибке close. Повторный SIGTERM во время owned cleanup не прерывает его единственный ограниченный путь. SIGKILL, потеря хоста и невозможность записи квитанции могут оставить UNKNOWN.
- Глобальные права, модели, маршруты и старые frozen операции не изменяются. Новых CLI, observer, daemon или библиотек нет.

# TokenBand 0.6.8 — experimental

Локальный выпуск от 20 ноября 2026 года; ревизия 20261120.3.

- Существующий диалог настройки продолжает исходную разрешённую задачу при достаточных настройках; задаёт только недостающие вопросы, без обязательного меню или отдельного визарда.
- По «настрой сам» используются известные разрешённые варианты без повторного выбора режима настройки; точечная правка затрагивает выбранное и необходимые зависимости.
- Краткий итог отличает подготовку, выполненные проверки и реальные возможности. Сохранённые режимы, роли, разрешения и незавершённые операции сохраняются.
- Уточнены метаданные выбранного TEXT-подключения и отдельная регистрация native-маршрута. Исполняемый код, schema, CLI и настройки хоста не изменены.

# TokenBand 0.6.7 — experimental

Локальный выпуск от 20 ноября 2026 года; ревизия 20261120.2.

- Менеджер показывает содержательный результат исследования, плана, предложения или работы прямо в разговоре: вывод, существенные ограничения, следующий шаг и необходимое решение человека.
- Полезный промежуточный вывод обозначается как черновик; независимая приёмка и фактическое внедрение различаются.
- По умолчанию нет предложений расширенных данных и ссылок на внутренние артефакты. Нужные источники и существенные риски сохраняются.
- Правило не вводит новые согласования, уведомления, таймеры или изменения прав и не задерживает Stop. Исполняемый код не изменён.

Previous public package: [0.6.6 release notes](docs/releases/0.6.6.md).
