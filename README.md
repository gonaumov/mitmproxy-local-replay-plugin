1. mitmdump -vw C:\Users\naumovg\Documents\mitmproxy\recorded_flow.mitm --set save_stream_all=true
2. del C:\Users\naumovg\Documents\recorded_flows.mitm
3. mitmdump -vS C:\Users\naumovg\Documents\mitmproxy\recorded_flow.mitm --server-replay-extra=kill --server-replay-reuse -s C:\Users\naumovg\Documents\mitmproxy\rewrite_host.py

The Chrome extention which I used:
Simple Proxy Switcher
3.3.2