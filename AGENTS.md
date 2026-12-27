## Рабочий процесс: grill* + OpenSpec

В этом проекте `openspec-explore` не используется. Этап исследования проблемы,
выявления скрытых допущений и уточнения требований выполняется через навыки
`grill-me`, `grill-with-docs` или `grilling`.

1. Исследование: запускать `grill*` (при сверке с arc42/ADR и глоссарием — `grill-with-docs`).
   Результат этапа — прояснённые решения, список открытых вопросов или черновик ADR.
   Файлы репозитория на этом этапе меняются только после явного подтверждения человека.
2. Фиксация истины: значимые решения переносятся в `docs/arc42/`, `docs/adr/` и глоссарий.
   `draft` и итоги чата не считаются согласованным решением.
3. Спецификация изменения: после фиксации требований вызывать `openspec-propose`.
   Каждый change должен ссылаться на ID требования (`FR/NFR/ORG-...`) и релевантный раздел
   `docs/arc42/` или `docs/adr/`.
4. Реализация: вызывать `openspec-apply-change` только после ревью пакета change человеком.
   Ограничивать выполнение конкретным вертикальным срезом и подтверждать результат diff и тестами.
5. Закрытие: `openspec-sync-specs` обновляет только `openspec/specs/` (не arc42/ADR).
   `openspec-archive-change` выполняется после приёмки человеком.

## Формат коммитов (Conventional Commits + OpenSpec)

После завершения этапа агент НЕ выполняет `git commit` и `git push` без явного
разрешения пользователя, но обязан предложить готовое сообщение коммита по шаблону:

<type>(<scope>): <краткое описание в повелительном наклонении>

<опционально: 1 строка сути изменения, без пересказа diff>

OpenSpec-Change: <change-id>
OpenSpec-Stage: <propose | update | apply | sync | archive>
Req: <FR/NFR/ORG-... или N/A>
ADR: <ADR-NNNN или N/A>

Типы по этапам:
- Фиксация итогов grill* в docs/: `docs(adr|arc42|glossary|research): ...`
- openspec-propose / update / archive: `chore(openspec): ...`
- openspec-apply-change: `feat|fix|test(<module>): ...`
- openspec-sync-specs: `docs(specs): ...`
