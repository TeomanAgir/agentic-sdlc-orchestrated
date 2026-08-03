# agentic-sdlc-orchestrated — Orchestrator Deneyi

[agentic-sdlc](https://github.com/TeomanAgir/agentic-sdlc) repo'sunun ikiz
deneyi. Aynı iş (SDLC aşamalarını headless agent'larla otomatize etmek),
**zıt koordinasyon deseni**: choreography yerine **orchestration**.

## İki desenin karşılaştırması

| | agentic-sdlc (choreography) | Bu repo (orchestration) |
|---|---|---|
| Koordinasyon | Merkez yok; her agent bağımsız workflow | Tek `pipeline.yml` her adımı sırayla sürer |
| Tetikleme | GitHub event'leri (label, PR, workflow_run) | İnsan pipeline'ı elle başlatır (`workflow_dispatch`) |
| State | Label state machine (issue üstünde) | Job output + artifact (run'ın içinde) |
| İnsan onayı | Label ekleme (`agent:plan-approved`) | GitHub Environment gate (required reviewer) |
| Adımlar arası veri | GitHub artefaktları (comment'ler) | Artifact dosyaları (plan.md, verdict.txt) |
| Hata yönetimi | Ayrı event-tetiklemeli Triage agent | Pipeline içi `triage` job'ı (`if: failure()`) |
| Akış görünürlüğü | Dağınık (5 workflow'un koşuları) | Tek run — tüm zincir tek ekranda |

## Mimari

```
insan: gh workflow run pipeline.yml -f issue=<N>
        │
        ▼
   [plan job] ── plan.md artifact + issue comment
        │
        ▼
   [approve_plan] ◀── insan, Environment gate'te onaylar (plan'ı issue'dan okur)
        │
        ▼
   [implement job] ── branch + testler + PR  (PR no → job output)
        │
        ▼
   [review job] ── review comment + verdict.txt (APPROVE / REQUEST_CHANGES)
        │                                   │
        │ APPROVE                           │ REQUEST_CHANGES → pipeline durur
        ▼
   [merge_gate] ◀── insan, Environment gate'te onaylar → PR squash-merge
        
   [triage job] ── herhangi bir job düşerse kök neden analizini issue'ya yazar
```

## Kullanım

1. Issue aç (net, kapsamlı; "kapsam dışı" bölümü ekle).
2. Pipeline'ı başlat: `gh workflow run pipeline.yml -f issue=<N>`
   (veya Actions sekmesinden "Run workflow").
3. Plan issue'ya düşünce oku; Actions'taki bekleyen **plan-approval**
   gate'ini onayla (veya reddet — pipeline durur).
4. PR ve review'u bekle; review APPROVE ise **merge-approval** gate'ini
   onayla → PR otomatik merge olur, issue kapanır.
5. Herhangi bir adım kırılırsa triage'ın analizi issue'ya düşer;
   düzelt, pipeline'ı yeniden başlat (aynı komut).

Deney günlüğü: `EXPERIMENTS.md`. Choreography ikizinin dersleri ve kurulum:
oradaki `SETUP.md`.
