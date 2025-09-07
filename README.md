# Mitmproxy local replay plugin

At my work I needed to start a front-end application with production responses. 
Time ago I found a excellent tool which is called [Mitmproxy](https://www.mitmproxy.org/). 
Some people say the name is an abbreviation of 
Men In The Middle Proxy but if this is true or not I don't know.
Mitmproxy is a free and open source interactive HTTPS proxy, 
which has plenty of features
Some of them are:

Terminal and GUI support
Python scripting
Record and replay

You can write Mitmproxy addon's with Python and with them modify its behaviour. 
In order to reproduce a particular case and to be able to start an Angular 
application locally I needed to have a record to all responses. 
Mitmproxy can do this and you can keep the responses in specific to mitmproxy
format. However when it serves the responses it matches the host, the method, 
the referer and many other things. Also if the original responses contains CORS 
headers you still needs to change it accordingly. So I fixed these problems with
this simple mitmproxy plugin. The result which I achieved was when my locally
started application have been trying to access the production urls the locally 
started mitmproxy was serving the recorded responses without the client (the application in 
this case) to know it receives recorded responses. 

How I achieved this?

1. I've installed Mitmproxy.
2. I did setup of mitmproxy ssh certificates so the proxy can descript the ssh traffic.
3. I started mitmdump with this command:
```
mitmdump -vw C:\Users\myuser\Documents\mitmproxy\recorded_flow.mitm --set save_stream_all=true
```
4. I've installed Simple Proxy Switcher 3.3.2 and setup Chrome browser to connect to the proxy, instead 
directly to internet. 
5. I've opened the production site through Chrome and reproduced the case which I needed to reproduce locally. 
6. I stopped Mitmproxy and at this point I had the records which I needed to run againsts my application - the whole HTTPS handshakes, JSON responses and 
etc. However, this saved responses was from the production site and still not usable.  
7. I needed to implement rewrite_host.py mitmproxy plugin in order to change mathing behaviour of mitmproxy from recorded application host
to current application host and patch some cors related issues.
8. After this I was able to start mitmproxy with the following command and to use emulation of a production endpoints directly from my application:
```
mitmdump -vS C:\Users\myuser\Documents\mitmproxy\recorded_flow.mitm --server-replay-extra=kill --server-replay-reuse -s C:\Users\myuser\Documents\mitmproxy\rewrite_host.py
```

I am sharing this plugin and setup in case someone have the same problem and need the same setup. 

