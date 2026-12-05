# مكتبة websockify للغة APL

مكتبة websockify للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `websockify`.

## التثبيت

```
عمار مكتبة تحميل websockify
```

أو من داخل مشروعك:

```apl
استورد websockify
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `websockify`، فلازم تكون متسطبة:

```
pip install websockify
```

## الكلمات اللي بتضيفها

**124 عنصراً عربياً** (الدوال: 123، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويبسوكيفي_اوث_بلوجينس_أساس_بلوجين` | `websockify.auth_plugins.BasePlugin` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_أساس_بلوجين_اوثينتيكات` | `websockify.auth_plugins.BasePlugin.authenticate` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_اوثينتيكاتيون_خطأ` | `websockify.auth_plugins.AuthenticationError` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث` | `websockify.auth_plugins.BasicHTTPAuth` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_اوث_خطأ` | `websockify.auth_plugins.BasicHTTPAuth.auth_error` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_اوثينتيكات` | `websockify.auth_plugins.BasicHTTPAuth.authenticate` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_ديماند_اوث` | `websockify.auth_plugins.BasicHTTPAuth.demand_auth` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_فاليدات_كريدس` | `websockify.auth_plugins.BasicHTTPAuth.validate_creds` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_كلينت_سيرت_CN_اوث` | `websockify.auth_plugins.ClientCertCNAuth` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_كلينت_سيرت_CN_اوث_اوثينتيكات` | `websockify.auth_plugins.ClientCertCNAuth.authenticate` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_يكسبيكت_وريجين` | `websockify.auth_plugins.ExpectOrigin` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_يكسبيكت_وريجين_اوثينتيكات` | `websockify.auth_plugins.ExpectOrigin.authenticate` | دالة |
| `ويبسوكيفي_اوث_بلوجينس_ينفاليد_وريجين_خطأ` | `websockify.auth_plugins.InvalidOriginError` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_JSON_توكين_ابي` | `websockify.token_plugins.JSONTokenApi` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_JSON_توكين_ابي_بروسيس_نتيجة` | `websockify.token_plugins.JSONTokenApi.process_result` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_JWT_توكين_ابي` | `websockify.token_plugins.JWTTokenApi` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_JWT_توكين_ابي_لوكوب` | `websockify.token_plugins.JWTTokenApi.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_أساس_بلوجين` | `websockify.token_plugins.BasePlugin` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_أساس_بلوجين_لوكوب` | `websockify.token_plugins.BasePlugin.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API` | `websockify.token_plugins.BaseTokenAPI` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API_بروسيس_نتيجة` | `websockify.token_plugins.BaseTokenAPI.process_result` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API_لوكوب` | `websockify.token_plugins.BaseTokenAPI.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_اقرأ_فقط_توكين_ملف` | `websockify.token_plugins.ReadOnlyTokenFile` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_اقرأ_فقط_توكين_ملف_لوكوب` | `websockify.token_plugins.ReadOnlyTokenFile.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_بارس_ساورك_ارجس` | `websockify.token_plugins.parse_source_args` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ريديس` | `websockify.token_plugins.TokenRedis` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ريديس_لوكوب` | `websockify.token_plugins.TokenRedis.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ملف` | `websockify.token_plugins.TokenFile` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ملف_اسم` | `websockify.token_plugins.TokenFileName` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ملف_اسم_لوكوب` | `websockify.token_plugins.TokenFileName.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_توكين_ملف_لوكوب` | `websockify.token_plugins.TokenFile.lookup` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_ونيكس_دومين_سوكيت_ديريكتوري` | `websockify.token_plugins.UnixDomainSocketDirectory` | دالة |
| `ويبسوكيفي_توكين_بلوجينس_ونيكس_دومين_سوكيت_ديريكتوري_لوكوب` | `websockify.token_plugins.UnixDomainSocketDirectory.lookup` | دالة |
| `ويبسوكيفي_سيسلوغاندلير_ويبسوكيفي_سيس_سجل_هاندلير` | `websockify.sysloghandler.WebsockifySysLogHandler` | دالة |
| `ويبسوكيفي_سيسلوغاندلير_ويبسوكيفي_سيس_سجل_هاندلير_يميت` | `websockify.sysloghandler.WebsockifySysLogHandler.emit` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت` | `websockify.websocket.WebSocket` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_أغلق` | `websockify.websocket.WebSocket.close` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_اكسيبت` | `websockify.websocket.WebSocket.accept` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بونج` | `websockify.websocket.WebSocket.pong` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بينج` | `websockify.websocket.WebSocket.ping` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بيندينج` | `websockify.websocket.WebSocket.pending` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_ريكف` | `websockify.websocket.WebSocket.recv` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_ريكفمسج` | `websockify.websocket.WebSocket.recvmsg` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيليكت_سوبروتوكول` | `websockify.websocket.WebSocket.select_subprotocol` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند` | `websockify.websocket.WebSocket.send` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_ريسبونس` | `websockify.websocket.WebSocket.send_response` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_ريكويست` | `websockify.websocket.WebSocket.send_request` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_هيدير` | `websockify.websocket.WebSocket.send_header` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيندمسج` | `websockify.websocket.WebSocket.sendmsg` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_شوتدون` | `websockify.websocket.WebSocket.shutdown` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_كونيكت` | `websockify.websocket.WebSocket.connect` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_نهاية_هيديرس` | `websockify.websocket.WebSocket.end_headers` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_هاندل_بونج` | `websockify.websocket.WebSocket.handle_pong` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_هاندل_بينج` | `websockify.websocket.WebSocket.handle_ping` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_وانت_اقرأ_خطأ` | `websockify.websocket.WebSocketWantReadError` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_وانت_اكتب_خطأ` | `websockify.websocket.WebSocketWantWriteError` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير` | `websockify.websocketproxy.ProxyRequestHandler` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_اوث_كونيكتيون` | `websockify.websocketproxy.ProxyRequestHandler.auth_connection` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_جديد_ويبسوكيت_كلينت` | `websockify.websocketproxy.ProxyRequestHandler.new_websocket_client` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_جلب_تارجيت` | `websockify.websocketproxy.ProxyRequestHandler.get_target` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_دو_بروكسي` | `websockify.websocketproxy.ProxyRequestHandler.do_proxy` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_سيند_اوث_خطأ` | `websockify.websocketproxy.ProxyRequestHandler.send_auth_error` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_فاليدات_كونيكتيون` | `websockify.websocketproxy.ProxyRequestHandler.validate_connection` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_سيليكت_سل_فيرسيون` | `websockify.websocketproxy.select_ssl_version` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ليب_بروكسي_سيرفير` | `websockify.websocketproxy.LibProxyServer` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ليب_بروكسي_سيرفير_بروسيس_ريكويست` | `websockify.websocketproxy.LibProxyServer.process_request` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي` | `websockify.websocketproxy.WebSocketProxy` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_بول` | `websockify.websocketproxy.WebSocketProxy.poll` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_ستارتيد` | `websockify.websocketproxy.WebSocketProxy.started` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_شغّل_وراب_كمد` | `websockify.websocketproxy.WebSocketProxy.run_wrap_cmd` | دالة |
| `ويبسوكيفي_ويبسوكيتبروكسي_ويبسوكيفي_ينيت` | `websockify.websocketproxy.websockify_init` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت` | `websockify.websocketserver.HttpWebSocket` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_سيند_ريسبونس` | `websockify.websocketserver.HttpWebSocket.send_response` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_سيند_هيدير` | `websockify.websocketserver.HttpWebSocket.send_header` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_نهاية_هيديرس` | `websockify.websocketserver.HttpWebSocket.end_headers` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير` | `websockify.websocketserver.WebSocketRequestHandler` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين` | `websockify.websocketserver.WebSocketRequestHandlerMixIn` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_واحد_ريكويست` | `websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_one_request` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_وبجراد` | `websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_upgrade` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_ويبسوكيت` | `websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_websocket` | دالة |
| `ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_سيرفير` | `websockify.websocketserver.WebSocketServer` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_كومباتيبل_ويب_سوكيت` | `websockify.websockifyserver.CompatibleWebSocket` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_كومباتيبل_ويب_سوكيت_سيليكت_سوبروتوكول` | `websockify.websockifyserver.CompatibleWebSocket.select_subprotocol` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير` | `websockify.websockifyserver.WebSockifyRequestHandler` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_اوث_كونيكتيون` | `websockify.websockifyserver.WebSockifyRequestHandler.auth_connection` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_برينت_ترافيك` | `websockify.websockifyserver.WebSockifyRequestHandler.print_traffic` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_جديد_ويبسوكيت_كلينت` | `websockify.websockifyserver.WebSockifyRequestHandler.new_websocket_client` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_دو_GET` | `websockify.websockifyserver.WebSockifyRequestHandler.do_GET` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_دو_HEAD` | `websockify.websockifyserver.WebSockifyRequestHandler.do_HEAD` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_ريكف_فراميس` | `websockify.websockifyserver.WebSockifyRequestHandler.recv_frames` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سجل_ريكويست` | `websockify.websockifyserver.WebSockifyRequestHandler.log_request` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سجل_ميساج` | `websockify.websockifyserver.WebSockifyRequestHandler.log_message` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_أغلق` | `websockify.websockifyserver.WebSockifyRequestHandler.send_close` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_بونج` | `websockify.websockifyserver.WebSockifyRequestHandler.send_pong` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_بينج` | `websockify.websockifyserver.WebSockifyRequestHandler.send_ping` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_فراميس` | `websockify.websockifyserver.WebSockifyRequestHandler.send_frames` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فاليدات_كونيكتيون` | `websockify.websockifyserver.WebSockifyRequestHandler.validate_connection` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فمسج` | `websockify.websockifyserver.WebSockifyRequestHandler.vmsg` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فينيش` | `websockify.websockifyserver.WebSockifyRequestHandler.finish` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_قائمة_ديريكتوري` | `websockify.websockifyserver.WebSockifyRequestHandler.list_directory` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_مسج` | `websockify.websockifyserver.WebSockifyRequestHandler.msg` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل` | `websockify.websockifyserver.WebSockifyRequestHandler.handle` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل_وبجراد` | `websockify.websockifyserver.WebSockifyRequestHandler.handle_upgrade` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل_ويبسوكيت` | `websockify.websockifyserver.WebSockifyRequestHandler.handle_websocket` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_وارن` | `websockify.websockifyserver.WebSockifyRequestHandler.warn` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير` | `websockify.websockifyserver.WebSockifyServer` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_بدء_سيرفير` | `websockify.websockifyserver.WebSockifyServer.start_server` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_بول` | `websockify.websockifyserver.WebSockifyServer.poll` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_توب_جديد_كلينت` | `websockify.websockifyserver.WebSockifyServer.top_new_client` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_تيرمينات` | `websockify.websockifyserver.WebSockifyServer.terminate` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_جلب_سجل_فد` | `websockify.websockifyserver.WebSockifyServer.get_log_fd` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_جلب_لوجير` | `websockify.websockifyserver.WebSockifyServer.get_logger` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دايمونيز` | `websockify.websockifyserver.WebSockifyServer.daemonize` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_سيجتيرم` | `websockify.websockifyserver.WebSockifyServer.do_SIGTERM` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_سيجينت` | `websockify.websockifyserver.WebSockifyServer.do_SIGINT` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_هاندشاك` | `websockify.websockifyserver.WebSockifyServer.do_handshake` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_ستارتيد` | `websockify.websockifyserver.WebSockifyServer.started` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_سوكيت` | `websockify.websockifyserver.WebSockifyServer.socket` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_فالباك_سيجتشلد` | `websockify.websockifyserver.WebSockifyServer.fallback_SIGCHLD` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_فمسج` | `websockify.websockifyserver.WebSockifyServer.vmsg` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_مسج` | `websockify.websockifyserver.WebSockifyServer.msg` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_مولتيبروسيسينج_سيجتشلد` | `websockify.websockifyserver.WebSockifyServer.multiprocessing_SIGCHLD` | دالة |
| `ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_وارن` | `websockify.websockifyserver.WebSockifyServer.warn` | دالة |
| `ويبسوكيفي_ويبسوكيت_ويب_سوكيت_GUID` | `websockify.websocket.WebSocket.GUID` | ثابت |
