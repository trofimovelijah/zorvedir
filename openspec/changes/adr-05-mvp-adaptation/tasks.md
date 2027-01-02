# Tasks

## 1. ADR-05

- [x] 1.1 Создать `docs/adr/ADR-05-mvp-adaptation.md` в статусе `proposed`, дата 2027-01-02: контекст, варианты, решение, последствия, управление, связанные материалы; зафиксировать состав MVP, Docker Compose, NATS JetStream (fallback RabbitMQ), PostgreSQL (3 БД), Qdrant, каталог Рупора (файл/PG), Ollama/mlx-lm, Gemma/BGE-M3 как рабочих кандидатов, Kubernetes-кандидат, наблюдаемость MVP/цели, TLS-послабления и ресурсный профиль; точные версии не фиксировать. Проверка: `python3 scripts/adr_lint.py docs/adr/` — 0; обязательные секции присутствуют; статус `proposed`; Gemma/BGE-M3 названы кандидатами, а не каноном.

## 2. Развёртывание (07)

- [x] 2.1 Заменить в `docs/arc42/07-deployment-view.md` иллюстративный целевой стек решениями ADR-05: NATS JetStream, PostgreSQL, Qdrant, целевая наблюдаемость Prometheus/Grafana/OpenTelemetry; Kubernetes оставить кандидатом без фиксации. Проверка: в 07 нет формулировок «не выбран» для выбранных технологий; Kubernetes помечен как кандидат; ссылка на ADR-05 есть; `markdownlint-cli2 docs/arc42/07-deployment-view.md` — 0.
- [x] 2.2 Обновить в 07 раздел MVP и окружения: полный событийный контур, один хост, Docker Compose, `test` как локальный прототип, `prod` — целевой контур, локальный LLM-runtime на macOS/Linux, TLS-послабления, ресурсный профиль 32/64 ГБ и Linux 16 ГБ VRAM. Проверка: MVP-блок содержит выбранные решения и ресурсный профиль; stage/dev не введены; `markdownlint-cli2 docs/arc42/07-deployment-view.md` — 0.

## 3. Индекс и ссылки

- [x] 3.1 Добавить ADR-05 в `docs/arc42/09-architecture-decisions.md` (`proposed`); обновить `04`/`05`/`8.2` и целевую наблюдаемость в `8.4` в соответствии с решениями ADR-05 (выбранные технологии и ссылки вместо общего «ADR-MVP»). Проверка: строка ADR-05 в 09 есть; в 04/05/8.2 нет устаревшего «окончательный выбор — ADR-MVP»; 8.4 ссылается на ADR-05; `markdownlint-cli2` для 04/05/08/09 — 0.
- [x] 3.2 Добавить ADR-05 в `mkdocs.yml` и в дерево `docs/README.md`; проверить, что страница ADR-05 доступна в сборке. Проверка: запись есть в nav и README; `mkdocs build --strict` проходит; страница ADR-05 присутствует в собранном сайте.

## 4. Риски и техдолг (11)

- [x] 4.1 Актуализировать `docs/arc42/11-risks-and-technical-debt.md`: R-02/R-03/R-05/R-07 отражают принятые решения и остаточные риски; TD-01/TD-08 закрыты или переформулированы как остаточные; TD-07 остаётся открытым до проверки стека; упомянуть ресурсный профиль и послабления MVP. Проверка: строки обновлены; TD-07 не закрыт преждевременно; ссылки на ADR-05 есть; `markdownlint-cli2 docs/arc42/11-risks-and-technical-debt.md` — 0.

## 5. Проверка

- [x] 5.1 Запустить `markdownlint-cli2 'docs/**/*.md'`, `python3 scripts/adr_lint.py docs/adr/`, `git diff --check`, `.venv/bin/mkdocs build --strict`, `openspec validate adr-05-mvp-adaptation --strict`. Проверка: все команды завершаются с кодом 0; отчёт содержит результаты.
- [x] 5.2 Проверить границы: изменены только `docs/adr/ADR-05-mvp-adaptation.md`, `docs/arc42/04`, `05`, `07`, `08`, `09`, `11`, `mkdocs.yml`, `docs/README.md` и артефакты change; ADR-01–04 и требования/их статусы не изменены; код и реальные данные не затронуты; точные версии в ADR не закреплены. Проверка: `git status --short` и `git diff --stat` соответствуют списку.

## Workflow follow-up

- После ревью человеком перевести ADR-05 из `proposed` в `accepted` и обновить строку в 09; затем архивировать change.
- Capability-дельт нет (`skip_specs: true`), sync не требуется.
- Требования остаются `draft`; приёмка требований, MVP-реализация, многоарендность и `FR-ENR-010` остаются отдельными работами.
