#!/usr/bin/env python3
import syslog
import time
syslog.openlog(ident='alive')
while True:
	syslog.syslog('i am alive')
	time.sleep(10)

