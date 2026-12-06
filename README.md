<div align="center">

# 🛡️ Defensive Network Toolkit
# 🛡️ ابزارهای دفاعی شبکه

**Small, dependency-free Python tools for defensive network administration**
**ابزارهای کوچک پایتونی، بدون هیچ وابستگی، برای مدیریت دفاعی شبکه**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Wireshark](https://img.shields.io/badge/Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white)

✅ *15 tests passing | ۱۵ تست موفق*

</div>

---

## 🖼️ How It Works in One Picture | در یک تصویر چطور کار می‌کند

![How it works](docs/how-it-works.png)

**EN —** The tools read your own network's logs, count failed logins and flag the dangerous IPs. Below: the real output on the sample log.

**FA —** ابزارها لاگ شبکه خودت را می‌خوانند، ورودهای ناموفق را می‌شمارند و IPهای خطرناک را علامت می‌زنند. پایین تصویر: خروجی واقعی روی لاگ نمونه.

## 👋 About This Project | درباره این پروژه

**EN —** I built these tools for **defensive** network administration: checking my own systems, reviewing my own logs, and drafting firewall rules for my own infrastructure. I'm Hamed Asoodeh, and I bring 5 years of network support & security experience to this work (Wireshark/Nmap concepts, firewall configuration, Linux security, VPN administration).

**FA —** این ابزارها را برای مدیریت **دفاعی** شبکه ساختم: بررسی سیستم‌های خودم، بازبینی لاگ‌های خودم و آماده‌کردن پیش‌نویس قانون‌های فایروال برای زیرساخت خودم. من حامد آسوده‌ام و پنج سال تجربه پشتیبانی و امنیت شبکه را در این کار آورده‌ام (مفاهیم Wireshark و Nmap، پیکربندی فایروال، امنیت لینوکس و مدیریت VPN).

> ⚠️ **Authorised use only.** Run these tools only on systems and networks you own or have explicit, written authorisation to test. Port-checking a system you do not own may be illegal. The port checker defaults to localhost and refuses public targets unless you explicitly confirm authorisation.
>
> ⚠️ **فقط استفاده مجاز.** این ابزارها را فقط روی سیستم‌ها و شبکه‌هایی اجرا کنید که مال خودتان است یا برای آزمایش آن‌ها مجوز صریح و کتبی دارید. بررسی پورت سیستمی که مال شما نیست ممکن است غیرقانونی باشد. ابزار بررسی پورت به‌صورت پیش‌فرض روی localhost کار می‌کند و هدف‌های عمومی را رد می‌کند، مگر اینکه مجازبودن خودتان را صریح تأیید کنید.

---

## 🧰 Tools | ابزارها

| Tool | What it does |
|---|---|
| `port_checker.py` | TCP connect check for a short, explicit port list. Defaults to `127.0.0.1`; public targets require `--allow-external --i-am-authorised`. |
| `log_analyzer.py` | Parses sshd `Failed password` and UFW `DENY` lines, aggregates by source IP, flags likely brute-force sources at/above a threshold. Read-only. |
| `firewall_generator.py` | **Generates** iptables / nftables rules as text for review. Never applies them — no subprocess calls exist in the file. Supports restricting SSH to a trusted CIDR. |

| ابزار | کاری که انجام می‌دهد |
|---|---|
| `port_checker.py` | بررسی اتصال TCP برای یک فهرست کوتاه و صریح از پورت‌ها. پیش‌فرض آن `127.0.0.1` است؛ هدف‌های عمومی به `--allow-external --i-am-authorised` نیاز دارند. |
| `log_analyzer.py` | خط‌های `Failed password` در sshd و `DENY` در UFW را تجزیه می‌کند، بر اساس IP مبدأ جمع‌بندی می‌کند و مبدأهای محتملِ brute-force را در حد آستانه یا بالاتر از آن علامت می‌زند. فقط خواندنی است. |
| `firewall_generator.py` | قانون‌های iptables / nftables را به‌صورت متن برای بازبینی **تولید می‌کند**. هرگز آن‌ها را اعمال نمی‌کند — هیچ فراخوانی subprocess در فایل وجود ندارد. از محدودکردن SSH به یک CIDR مورد اعتماد پشتیبانی می‌کند. |

---

## 🟢 Super Simple Quick Start | شروع سریع خیلی ساده

**Step 1.** Open the terminal. (The terminal is the window where you type commands and press Enter.)
**قدم ۱.** ترمینال را باز کن. (ترمینال همان پنجره‌ای است که در آن دستور تایپ می‌کنی و Enter می‌زنی.)

**Step 2.** Go inside this folder:
**قدم ۲.** برو داخل همین پوشه:

```
cd defensive-network-toolkit
```

**Step 3.** Run the log checker. It reads a sample log file and finds hackers who tried many wrong passwords:
**قدم ۳.** بررسی‌کننده لاگ را اجرا کن. یک فایل لاگ نمونه را می‌خواند و کسانی را که رمز اشتباه زیاد امتحان کرده‌اند پیدا می‌کند:

```
python3 log_analyzer.py sample_data/sample_auth.log --threshold 5
```

**Step 4.** If you see an IP address in the result with the word "brute-force", it worked. That IP tried too many wrong passwords.
**قدم ۴.** اگر در نتیجه یک آدرس IP با کلمه «brute-force» دیدی، یعنی درست کار کرده. آن آدرس رمز اشتباه زیادی امتحان کرده است.

**Step 5.** Run the tests to check everything:
**قدم ۵.** تست‌ها را اجرا کن تا از سالم بودن همه‌چیز مطمئن شوی:

```
python3 -m unittest discover -s tests
```

**Step 6.** If the last line says `OK`, you are done. To stop or close, just close the terminal window.
**قدم ۶.** اگر خط آخر `OK` بود، کارت تمام است. برای بستن، کافی است پنجره ترمینال را ببندی.

## 🚀 Quick Start | شروع سریع

**EN —** Python 3.10+, stdlib only — nothing to install:

**FA —** پایتون ۳٫۱۰ یا بالاتر، فقط کتابخانه استاندارد — چیزی برای نصب وجود ندارد:

```bash
python3 port_checker.py                                # localhost: 22,80,443
python3 port_checker.py --host 192.168.1.10 --ports 22,443
python3 log_analyzer.py sample_data/sample_auth.log --threshold 5
python3 firewall_generator.py --format nftables --allow ssh,https --ssh-from 192.168.1.0/24
```

---

## ✅ Tests | تست‌ها

```bash
python3 -m unittest discover -s tests -v
```

---

## 🎯 Design Principles | اصول طراحی

**EN —**

- **Safe defaults:** localhost/lab first, default-drop firewall output, SSH source restriction.
- **No offensive capability:** no exploitation, banner grabbing, evasion, or credential attacks.
- **Review before apply:** generated firewall rules are text for a human change process, never auto-applied.

See `REVIEW.md` for the security review notes behind these choices.

**FA —**

- **پیش‌فرض‌های امن:** اول localhost و محیط آزمایشگاهی، خروجی فایروال با سیاست رد پیش‌فرض (default-drop)، و محدودسازی مبدأ SSH.
- **بدون هیچ قابلیت تهاجمی:** هیچ بهره‌برداری (exploitation)، بنرگربینگ، دورزدن یا حمله به اعتبارنامه‌ها وجود ندارد.
- **بازبینی پیش از اعمال:** قانون‌های فایروال تولیدشده متن‌هایی برای فرایند تغییر انسانی‌اند و هرگز به‌صورت خودکار اعمال نمی‌شوند.

یادداشت‌های بازبینی امنیتی پشت این انتخاب‌ها را در `REVIEW.md` می‌بینید.

---

## 📄 License | مجوز

**EN —** MIT — see `LICENSE`.

**FA —** MIT — فایل `LICENSE` را ببینید.
