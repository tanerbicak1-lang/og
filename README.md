# Originals Forwarder

@Stakelivechallenges kanalını dinler; içinde `Originals` geçen mesajları
@stakeoriginalch kanalına forward eder.

---

## VPS Kurulum (Amazon Linux 2023)

> Aşağıdaki komutlarda `ec2-user` Amazon Linux 2023'ün varsayılan kullanıcısıdır.
> Farklı bir kullanıcıyla bağlanıyorsan her yerde `ec2-user` yerine kendi kullanıcı adını yaz.

```bash
# 1. Klasör oluştur ve repoyu çek
sudo mkdir /opt/og
sudo chown ec2-user:ec2-user /opt/og
git clone https://github.com/tanerbicak1-lang/og /opt/og

# 2. Venv ve bağımlılıklar
cd /opt/og
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt

# 3. .env oluştur ve doldur
cp .env.example .env
nano .env

# 4. İlk çalıştırma — telefon doğrulaması (tek sefer)
.venv/bin/python main.py
# Kodu girdikten sonra Ctrl+C

# 5. Servis dosyasında kullanıcı adını kontrol et
# (ec2-user değilse nano originals-forwarder.service ile düzelt)

# 6. Servisi kur ve başlat
sudo cp originals-forwarder.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now originals-forwarder
sudo journalctl -u originals-forwarder -f
```

---

## Konfigürasyon

`.env.example` dosyasını `.env` olarak kopyala ve doldur:

| Değişken | Açıklama |
|---|---|
| `TELEGRAM_API_ID` | my.telegram.org'dan alınan API ID |
| `TELEGRAM_API_HASH` | my.telegram.org'dan alınan API Hash |
| `SESSION_NAME` | Oturum dosyası adı — VPS'teki diğer servislerden farklı olmalı |
| `SOURCE_CHANNEL` | Dinlenecek kanal (@ olmadan) |
| `DEST_CHANNEL` | Forward edilecek kanal (@ olmadan) |
| `KEYWORDS` | Virgülle ayrılmış anahtar kelimeler |
| `LOG_LEVEL` | `INFO` veya `DEBUG` |

> **`.env` ve `*.session` dosyaları `.gitignore`'da — GitHub'a asla gitmez.**
