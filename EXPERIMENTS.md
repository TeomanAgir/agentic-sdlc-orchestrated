# EXPERIMENTS — Deney Günlüğü (Orchestrator)

Choreography ikizi ([agentic-sdlc](https://github.com/TeomanAgir/agentic-sdlc))
ile aynı işi orchestration desenle yapan deney. Asıl araştırma sorusu:
**aynı SDLC otomasyonunda choreography ve orchestration pratikte nasıl
farklılaşıyor?** (kurulum maliyeti, hata ayıklama, görünürlük, esneklik,
koşu maliyeti)

Kayıt şablonu:

```
## <tarih> — <aşama / deneme adı>
- Beklenti:
- Ne oldu:
- Değişiklik:
- Sonuç / ders (choreography ile kıyas):
```

---

## 2026-08-03 — Kurulum (Faz 0 eşleniği)

- Beklenti: choreography repo'sunun SETUP.md checklist'i baştan uygulanırsa
  oradaki 15 hatanın hiçbiri tekrarlanmaz; tek pipeline dosyası, 5 ayrı
  workflow'dan daha hızlı kurulur.
- Tasarım kararları:
  - İnsan onayları label değil **Environment gate** (plan-approval,
    merge-approval) — orchestration'ın doğal onay mekanizması.
  - Adımlar arası veri **artifact** ile taşınır (plan.md → implement);
    Implementer issue comment'i değil plan dosyasını okur (context
    assembly farkı: choreography'de "GitHub'dan topla", burada "sana
    verileni kullan").
  - Reviewer makine-okur **verdict** üretir (APPROVE/REQUEST_CHANGES) —
    pipeline'ın dallanması agent çıktısına deterministik bağlanır;
    choreography'de bu karar insana bırakılmıştı.
  - Blocked sinyali: çıktı dosyasının ilk satırı `## Agent Blocked` →
    workflow step'i algılar, job düşer, triage devreye girer. (İlk repo'nun
    "artefakt-tabanlı state" dersi burada doğuştan uygulanıyor.)
  - Triage ayrı bir event workflow'u değil, aynı run içinde `if: failure()`
    job'ı — hata yönetimi in-band.
- Ne oldu: (kurulum sonrası doldurulacak)
- Sonuç / ders: (doldurulacak)
