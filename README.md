# my-first-devops
```
sudo apt update && sudo apt upgrade -y (слева команда подхватывает правую, у- подтверждает(автомат) &&(И) sudo apt update обновление списков пакета, sudo apt upgrade обновление всего)
nano den (консоль для блокнота)
cd (смена директории) 
ls (посмотреть список) 
apt install git (установка пакетов)
pwd (показать рабочую директорию)
git -v (проверить версию гита)
```

```
┌──(den㉿kali)-[~/neostack]
└─$ git -v
git version 2.53.0
```

### Сгенеровал ssh ключи
```
┌──(den㉿kali)-[~/.ssh/agent]
└─$ ssh-keygen
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/den/.ssh/id_ed25519):
Enter passphrase for "/home/den/.ssh/id_ed25519" (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/den/.ssh/id_ed25519
Your public key has been saved in /home/den/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:AL6uy8v7ndKlzCSglPF/1Cibz8bKTkSqBG/LBup2pQM den@kali
The key's randomart image is:
+--[ED25519 256]--+
|    .            |
| . . .           |
|. + ... o        |
|.+..oo + .       |
|ooooo.= S        |
|+E.oo=...        |
|..= +B=o         |
|.= =+.=*         |
|..O=+==          |
+----[SHA256]-----+

┌──(den㉿kali)-[~/.ssh/agent]
└─$ cat /home/den/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIFaCCbjhPx+jXJjf3NeUesKd069CbD8y3vcFAgf22VS0 den@kali

┌──(den㉿kali)-[~/.ssh/agent]
└─$
```

### Установка в системную  папку
```
┌──(den㉿kali)-[~]
└─$ sudo install -m 755 alive.py /usr/local/bin/
```
```
nano /etc/systemd/system/alive.service
```
```
[Unit]
Description=Neo Stack
After=network.target

[Service]
User=nobody
Group=nogroup
ExecStart=/usr/bin/python3 /usr/local/bin/alive.py
Restart=on-failure
MemoryMax=50M
CPUQuota=20%
StandardOutput=journald
StandarErroe=journald
SyslogIdentifier=alive

[Install]
WantedBy=multi-user.target
```

### Запуск службы 

```
┌──(den㉿kali)-[~]
└─$ sudo ls /etc/systemd/system/alive.service
/etc/systemd/system/alive.service

### Старт (запуск самого приложения)
┌──(den㉿kali)-[~]
└─$ sudo systemctl start alive.service
```
### Проверка логов (флаг -u отвечающий за юнит)
```
┌──(den㉿kali)-[~]
└─$ sudo journalctl -u alive.service
Apr 01 15:38:34 kali systemd[1]: [🡕]  /etc/systemd/system/alive.service:6: Special user nobody configured, this is not s>
Apr 01 15:38:34 kali systemd[1]: /etc/systemd/system/alive.service:12: Failed to parse output specifier, ignoring: jour>
Apr 01 15:38:34 kali systemd[1]: /etc/systemd/system/alive.service:13: Unknown key 'StandarErroe' in section [Service],>
Apr 01 15:38:34 kali systemd[1]: Started alive.service - Neo Stack.
```
### Остановка сервиса (стоп самого приложения) 
```
┌──(den㉿kali)-[~]
└─$ sudo systemctl stop alive.service
```
### Статус (loaded загрузка логов, active статус приложения на текущий момент)
```
┌──(den㉿kali)-[~]
└─$ sudo systemctl status alive.service
○ alive.service - Neo Stack
     Loaded: loaded (/etc/systemd/system/alive.service; disabled; preset: disabled)
     Active: inactive (dead)
```


