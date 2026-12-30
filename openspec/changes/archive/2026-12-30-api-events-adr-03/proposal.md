# Proposal

## Why

ADR-01 принял событийно-ориентированную архитектуру, а ADR-02 — границы контейнеров, но раздел 8.2 «API и события» остаётся пустым: не зафиксированы стиль интеграций, каталог событий и синхронных API, гарантии доставки, порядок, схема/версии контрактов и безопасность интеграций. Без этого нельзя согласованно реализовать контейнеры, описать взаимодействия в 06 и перейти к MVP.

## What Changes

- Заполнить в `docs/arc42/08-crosscutting-concepts.md` раздел 8.2 «API и события»: модель интеграций (гибрид «событийный стержень + синхронные API на границах»), каталог событий, каталог API, блок схемы и версионирования, блок «Безопасность интеграций».
- Создать `docs/adr/ADR-03-api-and-events.md` (статус `proposed`) с контекстом, вариантами, решением, последствиями и управлением; включить две sequence-диаграммы ключевых потоков. Зафиксировать: `at-least-once + идемпотентность + повтор/DLQ`, порядок в пределах ключа, продюсеров/потребителей в формате «логический компонент 8.1 + контейнер-алиас», безопасность как часть контракта; брокер не выбирать (требования + факторы ADR-02, выбор — ADR-MVP).
- Обновить индекс `docs/arc42/09-architecture-decisions.md`, навигацию `mkdocs.yml` и `docs/README.md`.
- Не менять `06`, `8.3`, `8.4`, `8.1`, `03` и `05`; расхождения трассировки и актуализация требований ведутся отдельными задачами (`traceability-sync`, `requirements-grill`).

## Capabilities

### New Capabilities

Нет: изменение документационное, поведение системы не меняется. В `.openspec.yaml` установлено `skip_specs: true`.

### Modified Capabilities

Нет.

## Impact

Затрагиваются:

- `docs/arc42/08-crosscutting-concepts.md` — раздел 8.2;
- `docs/adr/ADR-03-api-and-events.md` — новая запись (создаётся на этапе apply);
- `docs/arc42/09-architecture-decisions.md`, `mkdocs.yml`, `docs/README.md` — индекс и навигация.

Не затрагиваются: `docs/arc42/06-runtime-view.md` (сценарии — отдельная задача), подразделы 8.1, 8.3 и 8.4 файла `docs/arc42/08-crosscutting-concepts.md`, `docs/arc42/03-context-and-scope.md`, `docs/arc42/05-building-block-view.md`.

Требования: `FR-ING-001`–`FR-ING-005`, `FR-NRM-001`–`FR-NRM-005`, `FR-DET-001`–`FR-DET-010`, `FR-ENR-001`–`FR-ENR-007`, `FR-OPS-001`–`FR-OPS-004`, `NFR-REL-001`, `NFR-REL-002`, `NFR-SEC-001`, `NFR-SEC-002`, `NFR-AUD-001`, `NFR-AUD-002`, `NFR-QUA-002`; ограничения `CON-TEC-003`, `CON-TEC-006`, `CON-REG-005`. Ссылки: `docs/arc42/03-context-and-scope.md`, `docs/arc42/05-building-block-view.md`, `docs/arc42/08-crosscutting-concepts.md`, `docs/adr/ADR-01-architecture-style.md`, `docs/adr/ADR-02-container-boundaries.md`.

Код, API и реальные данные не затрагиваются. Реальные логи, pcap, IMSI, MSISDN, IMEI, IP, TEID, геолокация и секреты в документах не используются.
