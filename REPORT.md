without ECMP:
mininet> h421 iperf -s &
mininet> h111 iperf -c h421 -P 4
------------------------------------------------------------
Client connecting to 192.168.43.2, TCP port 5001
TCP window size: 85.3 KByte (default)
------------------------------------------------------------
[  2] local 192.168.11.2 port 46442 connected with 192.168.43.2 port 5001
[  3] local 192.168.11.2 port 46472 connected with 192.168.43.2 port 5001
[  1] local 192.168.11.2 port 46458 connected with 192.168.43.2 port 5001
[  4] local 192.168.11.2 port 46482 connected with 192.168.43.2 port 5001
[ ID] Interval       Transfer     Bandwidth
[  1] 0.0000-17.8710 sec  5.00 MBytes  2.35 Mbits/sec
[  3] 0.0000-18.2097 sec  4.13 MBytes  1.90 Mbits/sec
[  2] 0.0000-18.2097 sec  6.38 MBytes  2.94 Mbits/sec
[  4] 0.0000-18.2097 sec  5.13 MBytes  2.36 Mbits/sec
[SUM] 0.0000-11.4703 sec  20.6 MBytes  15.1 Mbits/sec
[ CT] final connect times (min/avg/max/stdev) = 80.134/80.224/80.419/0.131 ms (tot/err) = 4/0

with ECMP:
mininet> h421 iperf -s &
mininet> h111 iperf -c h421 -P 4
[  2] local 192.168.11.2 port 48144 connected with 192.168.43.2 port 5001
------------------------------------------------------------
Client connecting to 192.168.43.2, TCP port 5001
TCP window size: 85.3 KByte (default)
------------------------------------------------------------
[  1] local 192.168.11.2 port 48158 connected with 192.168.43.2 port 5001
[  4] local 192.168.11.2 port 48150 connected with 192.168.43.2 port 5001
[  3] local 192.168.11.2 port 48174 connected with 192.168.43.2 port 5001
[ ID] Interval       Transfer     Bandwidth
[  3] 0.0000-13.9916 sec  7.88 MBytes  4.72 Mbits/sec
[  1] 0.0000-14.0078 sec  7.88 MBytes  4.72 Mbits/sec
[  2] 0.0000-14.5396 sec  8.50 MBytes  4.90 Mbits/sec
[  4] 0.0000-14.5396 sec  8.50 MBytes  4.90 Mbits/sec
[SUM] 0.0000-11.0147 sec  32.8 MBytes  24.9 Mbits/sec

reuse asn with ECMP:
mininet> h421 iperf -s &
mininet> h111 iperf -c h421 -P 4 
------------------------------------------------------------
Client connecting to 192.168.43.2, TCP port 5001
TCP window size: 85.3 KByte (default)
------------------------------------------------------------
[  2] local 192.168.11.2 port 44382 connected with 192.168.43.2 port 5001
[  1] local 192.168.11.2 port 44370 connected with 192.168.43.2 port 5001
[  3] local 192.168.11.2 port 44392 connected with 192.168.43.2 port 5001
[  4] local 192.168.11.2 port 44404 connected with 192.168.43.2 port 5001
[ ID] Interval       Transfer     Bandwidth
[  2] 0.0000-13.9234 sec  7.88 MBytes  4.74 Mbits/sec
[  4] 0.0000-14.0362 sec  7.88 MBytes  4.71 Mbits/sec
[  3] 0.0000-14.5360 sec  8.50 MBytes  4.91 Mbits/sec
[  1] 0.0000-14.5360 sec  8.50 MBytes  4.91 Mbits/sec
[SUM] 0.0000-10.9277 sec  32.8 MBytes  25.1 Mbits/sec