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

## 2026-08-03 — İlk uçtan uca pipeline turu (issue #3: ?q= araması)

Görev, choreography ikizindeki issue #5 ile birebir aynı — ilk doğrudan kıyas.

- Ne oldu: plan (116s, $0.37) → plan-approval gate → implement (140s,
  $0.67, PR #4) → review (127s, $0.41, verdict: APPROVE) → merge-approval
  gate → merge. Agent maliyeti toplam **~$1.46** (Opus 5; choreography'deki
  aynı görev Sonnet 5 ile ~$0.90'dı — model farkı, desen farkı değil).
- Tek hata: merge_gate, pipeline koşarken main ilerlediği için (BEHIND
  branch + strict check) düz merge'de düştü. Düzeltme: update-branch →
  auto-merge → merge'i bekleme döngüsü; timeout 15 dk. Bu, orchestration'a
  özgü bir kırılganlık: choreography'de merge insandaydı ve auto-merge
  bunu zaten çözüyordu; pipeline merge'i üstlenince aynı sağlamlığı
  açıkça kodlamak gerekti.
- Rerun deneyimi: `gh run rerun --failed` yalnızca düşen job'ı koşturdu ve
  environment gate yeniden onay istedi — orchestration'ın kurtarma hikâyesi
  (tek run içinde, bağlam kaybı yok) choreography'nin label-reset ritüelinden
  belirgin daha temiz.
- Kurulum kıyası: SETUP.md checklist'i sayesinde choreography'nin 15
  hatasından hiçbiri tekrarlanmadı; kurulumdan ilk yeşil tura tek oturumda
  gelindi (choreography'de aynı yol 4 fix PR'ı sürmüştü).
- Gözlem — görünürlük: tüm zincir tek run ekranında; choreography'de aynı
  akış 3 koşu + 2 label geçişine dağılmıştı. Buna karşılık esneklik ters
  yönde: choreography'de Reviewer her PR'da bedavaya koşuyor (insan
  PR'ları dahil); pipeline'da review yalnızca pipeline'ın açtığı PR'lar
  için var.
- Sonuç / ders: her iki desen de aynı görevi başarıyla bitirdi. İlk izlenim:
  orchestration'ın güçlü yanı okunabilirlik + kurtarma; choreography'nin
  güçlü yanı organik genişleme (yeni bir event aboneliği eklemek, pipeline'a
  job dikmekten ucuz). Kesin hüküm için daha çok tur gerekli.
