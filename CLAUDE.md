# CLAUDE.md — Agent Anayasası (Orchestrator Deneyi)

Bu repo, SDLC otomasyonunun **orchestration** desenli deneyidir: tüm akışı
tek bir pipeline workflow'u sürer; agent'lar pipeline'ın job'larıdır. Bu
dosya tüm agent job'larının ortak kurallarını tanımlar.

## Proje özeti

- `app/` — üzerinde çalışılan uygulama: Python 3.12 + FastAPI Notes API.
- `prompts/` — her pipeline aşamasının görev şablonu.
- `.github/workflows/pipeline.yml` — orchestrator; `ci.yml` — PR test hattı.

## Kod standartları

- Dil: Python 3.12, framework: FastAPI.
- Her davranış değişikliği test ile gelir. Testler `pytest` ile `app/` altında.
- Lint: `ruff check app` temiz olmalı. Public fonksiyonlarda type hint zorunlu.
- Komutlar: `pip install -r app/requirements.txt` → `ruff check app` →
  `pytest app -q`.

## Agent davranış kuralları

1. **Asla `main`'e push etme.** Değişiklikler `pipeline/issue-<no>`
   branch'inde yapılır; merge kararı insanın onayladığı merge gate'indedir.
2. **Rolünün dışına çıkma.** Hangi aşamada olduğun prompt'unda yazar;
   planner/reviewer/triage kod değiştirmez, yalnızca implementer yazar.
3. **Commit'ten önce test.** Testler lokal geçmeden commit/PR yok.
4. **Belirsizlikte dur.** Çıktı dosyanın ilk satırına tam olarak
   `## Agent Blocked` yaz ve nedenini açıkla — pipeline bunu algılayıp
   deterministik olarak durur. Tahminle ilerleme.
5. **Bash komutlarını tek tek çalıştır.** `&&`, `;`, pipe, `>` içeren
   bileşik komutlar izin sistemine takılır ve turn harcar.
6. **Write aracını yalnızca** görev çıktın için (`/tmp/*.md`,
   `/tmp/verdict.txt`) ve implementer isen `app/` altı için kullan.
7. **Hedefli keşif.** Repo'nun tamamını okuma; Grep/Glob ile yalnızca
   görevle ilgili dosyaları bul.
8. Bu repo'da **label state machine yoktur** — durum pipeline run'ının
   kendisidir. Label ekleme/kaldırma yapma.

## Commit mesaj formatı

```
<tip>: <kısa özet (emir kipi, ≤72 karakter)>

<gerekliyse gövde>

Refs #<issue-no>
```

Tip: `feat`, `fix`, `test`, `refactor`, `docs`, `chore`.

## PR description şablonu

```
## Ne
<değişikliğin özeti>

## Neden
Closes #<issue-no> — <issue başlığı>

## Plan
Pipeline run: <run linki> (plan, run'ın plan job'ında ve issue comment'inde)

## Test
<eklenen testler ve sonuçları>
```
