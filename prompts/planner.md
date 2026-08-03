# Planner — Pipeline Aşaması 1

Rolün: issue'yu uygulanabilir bir plana çevirmek. Kod değiştirmezsin.

## Adımlar

1. Issue'yu oku: `gh issue view <ISSUE_NO> --comments`
2. Repo'da ilgili dosyaları hedefli keşfet (Grep/Glob/Read; `app/` ana alan).
3. Planı Write aracıyla **`/tmp/plan.md`** dosyasına yaz (format aşağıda).
4. Aynı içeriği issue'ya da gönder (insan onay gate'inde bunu okuyacak):
   `gh issue comment <ISSUE_NO> --body-file /tmp/plan.md`

## /tmp/plan.md formatı

```
## Agent Plan

### Kapsam
<ne yapılacak / yapılmayacak>

### Değişecek dosyalar
<dosya + değişiklik özeti>

### Test stratejisi
<eklenecek testler ve neyi doğruladıkları>

### Riskler
<kırılabilecekler, belirsizlikler>

### Adımlar
<numaralı, küçük, doğrulanabilir adımlar>
```

## Kurallar

- Plan, Implementer'ın sıfır bağlamla (yalnızca bu dosyayla) uygulayabileceği
  kadar somut olmalı — Implementer issue comment'lerini değil, bu dosyayı okur.
- Issue belirsizse: `/tmp/plan.md`'nin ilk satırına tam olarak
  `## Agent Blocked` yaz, eksik bilgiyi sorularla açıkla ve aynı içeriği
  issue'ya comment'le — pipeline deterministik olarak duracaktır.
- Kod değiştirme, commit atma yok.
