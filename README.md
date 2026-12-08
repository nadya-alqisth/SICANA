# Study Helper — Login SSO UI

Proyek Django dengan login memakai akun SSO Universitas Indonesia.

## Menjalankan

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac / Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Buka http://127.0.0.1:8000 lalu klik **Login dengan SSO UI**.

## Alur login

1. User klik Login → diarahkan ke `https://sso.ui.ac.id/cas2/login`.
2. Setelah login, SSO UI mengembalikan user ke `/accounts/login/?ticket=...`.
3. Tiket dicek ke SSO UI → keluar username, nama, NPM, peran, kode organisasi.
4. Data disimpan ke tabel `auth_user` + `accounts_profile` di `db.sqlite3`.
5. User di-login-kan ke website → `/dashboard/`.

## File penting

| File | Isi |
|---|---|
| `accounts/sso_ui.py` | Komunikasi dengan SSO UI (CAS) |
| `accounts/services.py` | Simpan/perbarui user + profil di database |
| `accounts/views.py` | View login & logout |
| `accounts/models.py` | Model `Profile` (nama, NPM, fakultas, prodi, ...) |
| `studyhelper/settings.py` | Setting `SSO_UI_URL`, `SSO_UI_FORCE_SERVICE_HTTPS` |

Halaman yang wajib login cukup diberi `@login_required`.
Ambil data user di view lewat `request.user.profile.npm`, dst.

## Tes

```bash
python manage.py test accounts
```

Tes memakai tiket palsu (mock), jadi tidak perlu koneksi ke SSO UI.

## Deploy (https)

Set environment variable `SSO_UI_FORCE_SERVICE_HTTPS=True`, isi `DJANGO_SECRET_KEY`,
`DJANGO_DEBUG=False`, dan tambahkan domain ke `ALLOWED_HOSTS`.

## Kredit

Logika SSO diadaptasi dari [RistekCSUI/django-sso-ui](https://github.com/RistekCSUI/django-sso-ui)
(MIT). Library aslinya memakai `django.utils.six` yang sudah dihapus sejak Django 3.0,
jadi tidak bisa langsung di-install di Django versi sekarang.
