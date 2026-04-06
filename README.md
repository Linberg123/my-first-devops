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
### Переход и создание Ubuntu 24.04 (LVM) 
### Установка LVM-утилит
```
den@den:~$ sudo apt update
[sudo] пароль для den:
Сущ:1 http://ru.archive.ubuntu.com/ubuntu noble InRelease
Сущ:2 http://security.ubuntu.com/ubuntu noble-security InRelease
Сущ:3 http://ru.archive.ubuntu.com/ubuntu noble-updates InRelease
Сущ:4 http://ru.archive.ubuntu.com/ubuntu noble-backports InRelease
Чтение списков пакетов… Готово
Построение дерева зависимостей… Готово
Чтение информации о состоянии… Готово
Может быть обновлено 64 пакета. Запустите «apt list --upgradable» для их показа.
den@den:~$ sudo apt install lvm2 -y
Чтение списков пакетов… Готово
Построение дерева зависимостей… Готово
Чтение информации о состоянии… Готово
Уже установлен пакет lvm2 самой новой версии (2.03.16-3ubuntu3.2).
Обновлено 0 пакетов, установлено 0 новых пакетов, для удаления отмечено 0 пакетов, и 64 пакетов не обновлено.
```

### Просмотр в системе дисков в данный момент
```
den@den:~$ lsblk
NAME                      MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
fd0                         2:0    1     4K  0 disk
loop0                       7:0    0     4K  1 loop /snap/bare/5
loop1                       7:1    0 531,4M  1 loop /snap/gnome-42-2204/247
loop2                       7:2    0    74M  1 loop /snap/core22/2292
loop3                       7:3    0  18,5M  1 loop /snap/firmware-updater/210
loop4                       7:4    0  91,7M  1 loop /snap/gtk-common-themes/1535
loop5                       7:5    0  48,1M  1 loop /snap/snapd/25935
loop6                       7:6    0  10,8M  1 loop /snap/snap-store/1270
loop7                       7:7    0 251,7M  1 loop /snap/firefox/7766
loop8                       7:8    0   576K  1 loop /snap/snapd-desktop-integration/343
sda                         8:0    0    20G  0 disk
├─sda1                      8:1    0   953M  0 part /boot/efi
├─sda2                      8:2    0   1,8G  0 part /boot
└─sda3                      8:3    0  17,3G  0 part
  └─ubuntu--vg-ubuntu--lv 252:0    0  17,3G  0 lvm  /
sr0                        11:0    1  97,8M  0 rom  /media/den/CDROM
sr1                        11:1    1   6,2G  0 rom  /media/den/Ubuntu 24.04.4 LTS amd64
```
### Имеется ли свободное место
```
den@den:~$ sudo parted /dev/sda print free
[sudo] пароль для den:
Модель: VMware, VMware Virtual S (scsi)
Диск /dev/sda: 32,2GB
Размер сектора (логич./физич.): 512B/512B
Таблица разделов: gpt
Флаги диска:

Номер  Начало  Конец   Размер  Файловая система  Имя  Флаги
       17,4kB  1049kB  1031kB  Свободное место
 1     1049kB  1000MB  999MB   fat32                  загрузочный, esp
 2     1000MB  2879MB  1879MB  ext4
 3     2879MB  21,5GB  18,6GB
       21,5GB  32,2GB  10,7GB  Свободное место
```

### Воспользуемся утилитой parted чтобы расширить системный том

```
den@den:~$ sudo parted /dev/sda
```
### Сообщаем ядру об изменениях 
```
den@den:~$ sudo partprobe /dev/sda
```
### Расширение физического ядра
```
den@den:~$ sudo pvresize /dev/sda3
```
### Расширение тома (LV) забрал все свободное места из тома (VG)
```
sudo lvextend -l +100%FREE /dev/mapper/ubuntu--vg-ubuntu--lv
```
### Расширение файловую систему на логическом томе 
```
sudo resize2fs /dev/mapper/ubuntu--vg-ubuntu--lv
```
### Проверка расширение тома
```
den@den:~$ lsblk
NAME                      MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
fd0                         2:0    1     4K  0 disk
loop0                       7:0    0     4K  1 loop /snap/bare/5
loop1                       7:1    0    74M  1 loop /snap/core22/2292
loop2                       7:2    0 251,7M  1 loop /snap/firefox/7766
loop3                       7:3    0 531,4M  1 loop /snap/gnome-42-2204/247
loop4                       7:4    0  18,5M  1 loop /snap/firmware-updater/210
loop5                       7:5    0  91,7M  1 loop /snap/gtk-common-themes/1535
loop6                       7:6    0  10,8M  1 loop /snap/snap-store/1270
loop7                       7:7    0  48,1M  1 loop /snap/snapd/25935
loop8                       7:8    0   576K  1 loop /snap/snapd-desktop-integration/343
sda                         8:0    0    30G  0 disk
├─sda1                      8:1    0   953M  0 part /boot/efi
├─sda2                      8:2    0   1,8G  0 part /boot
└─sda3                      8:3    0  27,3G  0 part
  └─ubuntu--vg-ubuntu--lv 252:0    0  27,3G  0 lvm  /
sr0                        11:0    1  97,8M  0 rom  /media/den/CDROM
sr1                        11:1    1   6,2G  0 rom  /media/den/Ubuntu 24.04.4 LTS amd64
```
### Возникшие проблемы:
- Проблема 1: ошибка "SMBus Host Controller not enabled"
При загрузке Ubuntu в VMware появлялось сообщение об ошибке SMBus. Решение: в настройках VMware увеличил видеопамять с 4 МБ до 8 МБ. Ошибка исчезла.
- Проблема 2: описание: при попытке выполнить sudo pvs или sudo lvextend система выдавала "команда не найдена".
### Решение: установлены пакеты LVM:
```
sudo apt update
sudo apt install lvm2 -y
```
- Проблема 3: Insufficient free space при расширении LV
Описание: при попытке расширить LV командой sudo lvextend -L +10G возникла ошибка, что нет свободного места.
Решение: проблема была в том, что раздел /dev/sda3 не был расширен в parted. После выполнения resizepart 3 100% и pvresize свободное место появилось.

- Проблема 4: при подключении из Windows появилось предупреждение WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED
Решение: Удалён старый ключ из known_hosts:
```
ssh-keygen -R 
```
### Коммит и пуш всех изменений

```
cd ~/my-first-devops
```
### Добавить все файлы
```
git add .
```
### Проверить, что добавилось
```
git status
```

### Создать коммит
```
git commit -m "Добавлены все три задания: systemd, iptables, LVM"
```
### Отправить на GitHub
```
git push origin main
```
## Настройка файрвола с помощью иптаблес
### Разрешаем уже установленные соединения 
```
den@den:~$ sudo iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
```
### Добавление второго правила, которое разрешает подключение по ssh  с определенного ип-адреса
```
den@den:~$ iptables -A INPUT -p tcp --dport 22 -s 127.0.0.1 -j ACCEPT
```
### Запрещаем все входящие подключения 
```
den@den:~$ iptables -P INPUT DROP
```
### Разрешаем все исходящие подключения 
```
den@den:~$ sudo iptables -P OUTPUT ACCEPT
```
### Перенаправление порта на 8080 > 80
```
den@den:~$ sudo iptables -t nat -A PREROUTING -p tcp --dport 8080 -j REDIRECT --to-port 80
```
### Создаю отдельную директорию для правил
```
den@den:/etc$ mkdir firewall
```
### Создание скрипта firewall_rules.sh
```
den@den:/etc/firewall$ sudo nano firewall_rules.sh
```
```
#!/bin/bash
# сброс всех правил и применения политик по умолчанию
iptables -F
iptables -t nat -F
iptables -X
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

### также есть решение, что можно прописать эти же команды один раз и забыть про них, чтобы каждый раз не было установки при запуске линукс

# разрешаем установленные соединения
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# разрешаем ssh только с 127.0.0.1 (test)
iptables -A INPUT -p tcp --dport 22 -s 127.0.0.1 -j ACCEPT

# перенаправление порта 8080 > 80
iptables -t nat -A PREROUTING -p tcp --dport 8080 -j REDIRECT --to-port 80

echo "правила иптаблес успешно применены"
```
### Проверяем скрипт на исполняемость
```
den@den:/etc/firewall$ sudo chmod +x firewall_rules.sh
den@den:/etc/firewall$ sudo ./firewall_rules.sh
правила иптаблес успешно применены
den@den:/etc/firewall$ la
firewall_rules.sh
```
### И чтобы сохранить правила, можно доустановить iptables netpersistance
### Создание скрипта firewall_save.sh
```
#!/bin/bash
# firewall_save.sh - Сохраняет текущие правила iptables

# для систем с iptables-persistent

sudo iptables-save > /etc/iptables/rules.v4
echo "Правила сохранены в /etc/iptables/rules.v4"
```

# Альтернативный способ: в файл в текущей директории
```
iptables-save > ~/firewall_backup_rules.txt
echo "Резервная копия сохранена в ~/firewall_backup_rules.txt"
```
### Проверка правил скрипта firewall_rules.sh
```
den@den:/etc/firewall$ sudo /etc/firewall/firewall_rules.sh
правила иптаблес успешно применены
den@den:/etc/firewall$ sudo iptables -L -v
Chain INPUT (policy ACCEPT 7 packets, 544 bytes)
 pkts bytes target     prot opt in     out     source               destination
  262 22516 ACCEPT     all  --  any    any     anywhere             anywhere             state RELATED,ESTABLISHED
    0     0 ACCEPT     tcp  --  any    any     localhost            anywhere             tcp dpt:ssh

Chain FORWARD (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain OUTPUT (policy ACCEPT 254 packets, 22536 bytes)
 pkts bytes target     prot opt in     out     source               destination
```
```
den@den:/etc/firewall$ sudo iptables -t nat -L -v
Chain PREROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 REDIRECT   tcp  --  any    any     anywhere             anywhere             tcp dpt:http-alt redir ports 80

Chain INPUT (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain OUTPUT (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
```
## dpt:http-alt - это порт 80
### Проверка запрета входящих (кроме установленных нами)
```
C:\Windows\system32>ssh den@192.168.134.158
ssh: connect to host 192.168.134.158 port 22: Connection timed out
```
### Решил сделать через планировщик задач (cron), чтобы оптимизировать свою задачу под дальнейшие действия.
```
sudo crontab -e
```
### В самой утилите  пишем задачу для выполнения самой  утилиты
```
@reboot sudo /home/den/fr.sh
```
```
#!/bin/bash

iptables -F
iptables -t nat -F
iptables -X
iptables -Z

iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT
iptables -A INPUT -i lo -j ACCEPT

iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
iptables -A INPUT -s 192.168.1.100 -p tcp --dport 22 -m conntrack --ctstate NEW -j ACCEPT
iptables -A INPUT -p icmp --icmp-type echo-request -j ACCEPT
echo 1 > /proc/sys/net/ipv4/ip_forward

iptables -t nat -A PREROUTING -p tcp --dport 8080 -j DNAT --to-destination 127.0.0.1:80
iptables -t nat -A OUTPUT -p tcp --dport 8080 -j DNAT --to-destination 127.0.0.1:80
iptables -t nat -A POSTROUTING -p tcp -d 127.0.0.1 --dport 80 -j MASQUERADE

iptables -A INPUT -p tcp --dport 80 -j ACCEPT
iptables -A INPUT -p tcp --dport 8080 -j ACCEPT

echo "Правила применены"
iptables -L -n -v --line-numbers
```
### Подключение 192.168.1.100
```
C:\Windows\system32>ipconfig

Настройка протокола IP для Windows


Адаптер Ethernet Ethernet:

   DNS-суффикс подключения . . . . . :
   Локальный IPv6-адрес канала . . . : fe80::55d2:cea1:1752:2462%13
   IPv4-адрес. . . . . . . . . . . . : 192.168.1.100
```
