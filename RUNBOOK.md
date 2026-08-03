# RUNBOOK — Operasyon Notları (Orchestrator Deneyi)

## Secret'lar ve expiry takibi

| Secret / Kurulum | Nerede | Amaç | Expiry | Son kontrol |
|---|---|---|---|---|
| Claude GitHub App | Repo installation | claude-code-action auth'u | — (süresiz) | (kurulumda doldur) |
| `CLAUDE_CODE_OAUTH_TOKEN` | Repository secret | Anthropic auth (abonelik; `/install-github-app` oluşturur) | bilinmiyor — hata verirse komutu tekrar çalıştır | (kurulumda doldur) |
| `AGENT_GITHUB_PAT` | Repository secret | Implement'in PR'ının ci'yı, merge'ün main CI'ını tetikleyebilmesi | (choreography repo'suyla ortak PAT; ~2026-11-01) | (kurulumda doldur) |

Kural: expiry'den 1 hafta önce yenile; yenileyince "Son kontrol"ü güncelle.

## Kurulum

Ayrıntılı ilk-kurulum reçetesi ve tüm bilinen tuzaklar: choreography
ikizindeki [SETUP.md](https://github.com/TeomanAgir/agentic-sdlc/blob/main/SETUP.md).
Bu repo'ya özgü ekler:

1. `/install-github-app` bu repo için de çalıştırılmalı (App + secret).
2. Fine-grained PAT'in **bu repo'yu da kapsaması** gerekir (token
   ayarlarından Repository access'e ekle) — yoksa implement'in PR'ı ci'yı
   tetiklemez.
3. Environment'lar: `plan-approval` ve `merge-approval`, required
   reviewer = repo sahibi (kurulum scripti bölüm 3'e bakınız — API ile).

## Manuel müdahale prosedürleri

### Pipeline bir aşamada düştü
1. Issue'daki `## Agent Triage` comment'ini oku (triage job'ı otomatik yazar).
2. Sorunu gider (issue'yu netleştir / kodu düzelt).
3. Pipeline'ı yeniden başlat: `gh workflow run pipeline.yml -f issue=<N>`.
   Not: pipeline idempotent değildir — yarım kalan `pipeline/issue-<N>`
   branch'i/PR'ı varsa önce kapat/sil.

### Gate'te bekleyen onay
Actions → ilgili run → "Review deployments" → approve/reject.
Reject, pipeline'ı durdurur (tasarlanmış davranış).

### Yarım kalmış branch/PR temizliği
```
gh pr close <no> --delete-branch
# veya PR yoksa:
git push origin --delete pipeline/issue-<N>
```

## Haftalık maliyet gözlemi

| Hafta | Pipeline koşusu | Yaklaşık maliyet | Not |
|---|---|---|---|
| | | | |
