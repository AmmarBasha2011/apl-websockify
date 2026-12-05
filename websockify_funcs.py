"""مولّد تلقائياً — مكتبة websockify لـ APL.

مكتبة websockify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية websockify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBSOCKIFY_FUNCS = {
    "ويبسوكيفي_اوث_بلوجينس_أساس_بلوجين": "websockify.auth_plugins.BasePlugin",
    "ويبسوكيفي_اوث_بلوجينس_أساس_بلوجين_اوثينتيكات": "websockify.auth_plugins.BasePlugin.authenticate",
    "ويبسوكيفي_اوث_بلوجينس_اوثينتيكاتيون_خطأ": "websockify.auth_plugins.AuthenticationError",
    "ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث": "websockify.auth_plugins.BasicHTTPAuth",
    "ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_اوث_خطأ": "websockify.auth_plugins.BasicHTTPAuth.auth_error",
    "ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_اوثينتيكات": "websockify.auth_plugins.BasicHTTPAuth.authenticate",
    "ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_ديماند_اوث": "websockify.auth_plugins.BasicHTTPAuth.demand_auth",
    "ويبسوكيفي_اوث_بلوجينس_باسيك_HTTP_اوث_فاليدات_كريدس": "websockify.auth_plugins.BasicHTTPAuth.validate_creds",
    "ويبسوكيفي_اوث_بلوجينس_كلينت_سيرت_CN_اوث": "websockify.auth_plugins.ClientCertCNAuth",
    "ويبسوكيفي_اوث_بلوجينس_كلينت_سيرت_CN_اوث_اوثينتيكات": "websockify.auth_plugins.ClientCertCNAuth.authenticate",
    "ويبسوكيفي_اوث_بلوجينس_يكسبيكت_وريجين": "websockify.auth_plugins.ExpectOrigin",
    "ويبسوكيفي_اوث_بلوجينس_يكسبيكت_وريجين_اوثينتيكات": "websockify.auth_plugins.ExpectOrigin.authenticate",
    "ويبسوكيفي_اوث_بلوجينس_ينفاليد_وريجين_خطأ": "websockify.auth_plugins.InvalidOriginError",
    "ويبسوكيفي_توكين_بلوجينس_JSON_توكين_ابي": "websockify.token_plugins.JSONTokenApi",
    "ويبسوكيفي_توكين_بلوجينس_JSON_توكين_ابي_بروسيس_نتيجة": "websockify.token_plugins.JSONTokenApi.process_result",
    "ويبسوكيفي_توكين_بلوجينس_JWT_توكين_ابي": "websockify.token_plugins.JWTTokenApi",
    "ويبسوكيفي_توكين_بلوجينس_JWT_توكين_ابي_لوكوب": "websockify.token_plugins.JWTTokenApi.lookup",
    "ويبسوكيفي_توكين_بلوجينس_أساس_بلوجين": "websockify.token_plugins.BasePlugin",
    "ويبسوكيفي_توكين_بلوجينس_أساس_بلوجين_لوكوب": "websockify.token_plugins.BasePlugin.lookup",
    "ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API": "websockify.token_plugins.BaseTokenAPI",
    "ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API_بروسيس_نتيجة": "websockify.token_plugins.BaseTokenAPI.process_result",
    "ويبسوكيفي_توكين_بلوجينس_أساس_توكين_API_لوكوب": "websockify.token_plugins.BaseTokenAPI.lookup",
    "ويبسوكيفي_توكين_بلوجينس_اقرأ_فقط_توكين_ملف": "websockify.token_plugins.ReadOnlyTokenFile",
    "ويبسوكيفي_توكين_بلوجينس_اقرأ_فقط_توكين_ملف_لوكوب": "websockify.token_plugins.ReadOnlyTokenFile.lookup",
    "ويبسوكيفي_توكين_بلوجينس_بارس_ساورك_ارجس": "websockify.token_plugins.parse_source_args",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ريديس": "websockify.token_plugins.TokenRedis",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ريديس_لوكوب": "websockify.token_plugins.TokenRedis.lookup",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ملف": "websockify.token_plugins.TokenFile",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ملف_اسم": "websockify.token_plugins.TokenFileName",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ملف_اسم_لوكوب": "websockify.token_plugins.TokenFileName.lookup",
    "ويبسوكيفي_توكين_بلوجينس_توكين_ملف_لوكوب": "websockify.token_plugins.TokenFile.lookup",
    "ويبسوكيفي_توكين_بلوجينس_ونيكس_دومين_سوكيت_ديريكتوري": "websockify.token_plugins.UnixDomainSocketDirectory",
    "ويبسوكيفي_توكين_بلوجينس_ونيكس_دومين_سوكيت_ديريكتوري_لوكوب": "websockify.token_plugins.UnixDomainSocketDirectory.lookup",
    "ويبسوكيفي_سيسلوغاندلير_ويبسوكيفي_سيس_سجل_هاندلير": "websockify.sysloghandler.WebsockifySysLogHandler",
    "ويبسوكيفي_سيسلوغاندلير_ويبسوكيفي_سيس_سجل_هاندلير_يميت": "websockify.sysloghandler.WebsockifySysLogHandler.emit",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت": "websockify.websocket.WebSocket",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_أغلق": "websockify.websocket.WebSocket.close",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_اكسيبت": "websockify.websocket.WebSocket.accept",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بونج": "websockify.websocket.WebSocket.pong",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بينج": "websockify.websocket.WebSocket.ping",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_بيندينج": "websockify.websocket.WebSocket.pending",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_ريكف": "websockify.websocket.WebSocket.recv",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_ريكفمسج": "websockify.websocket.WebSocket.recvmsg",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيليكت_سوبروتوكول": "websockify.websocket.WebSocket.select_subprotocol",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند": "websockify.websocket.WebSocket.send",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_ريسبونس": "websockify.websocket.WebSocket.send_response",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_ريكويست": "websockify.websocket.WebSocket.send_request",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيند_هيدير": "websockify.websocket.WebSocket.send_header",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_سيندمسج": "websockify.websocket.WebSocket.sendmsg",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_شوتدون": "websockify.websocket.WebSocket.shutdown",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_كونيكت": "websockify.websocket.WebSocket.connect",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_نهاية_هيديرس": "websockify.websocket.WebSocket.end_headers",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_هاندل_بونج": "websockify.websocket.WebSocket.handle_pong",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_هاندل_بينج": "websockify.websocket.WebSocket.handle_ping",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_وانت_اقرأ_خطأ": "websockify.websocket.WebSocketWantReadError",
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_وانت_اكتب_خطأ": "websockify.websocket.WebSocketWantWriteError",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير": "websockify.websocketproxy.ProxyRequestHandler",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_اوث_كونيكتيون": "websockify.websocketproxy.ProxyRequestHandler.auth_connection",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_جديد_ويبسوكيت_كلينت": "websockify.websocketproxy.ProxyRequestHandler.new_websocket_client",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_جلب_تارجيت": "websockify.websocketproxy.ProxyRequestHandler.get_target",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_دو_بروكسي": "websockify.websocketproxy.ProxyRequestHandler.do_proxy",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_سيند_اوث_خطأ": "websockify.websocketproxy.ProxyRequestHandler.send_auth_error",
    "ويبسوكيفي_ويبسوكيتبروكسي_بروكسي_ريكويست_هاندلير_فاليدات_كونيكتيون": "websockify.websocketproxy.ProxyRequestHandler.validate_connection",
    "ويبسوكيفي_ويبسوكيتبروكسي_سيليكت_سل_فيرسيون": "websockify.websocketproxy.select_ssl_version",
    "ويبسوكيفي_ويبسوكيتبروكسي_ليب_بروكسي_سيرفير": "websockify.websocketproxy.LibProxyServer",
    "ويبسوكيفي_ويبسوكيتبروكسي_ليب_بروكسي_سيرفير_بروسيس_ريكويست": "websockify.websocketproxy.LibProxyServer.process_request",
    "ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي": "websockify.websocketproxy.WebSocketProxy",
    "ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_بول": "websockify.websocketproxy.WebSocketProxy.poll",
    "ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_ستارتيد": "websockify.websocketproxy.WebSocketProxy.started",
    "ويبسوكيفي_ويبسوكيتبروكسي_ويب_سوكيت_بروكسي_شغّل_وراب_كمد": "websockify.websocketproxy.WebSocketProxy.run_wrap_cmd",
    "ويبسوكيفي_ويبسوكيتبروكسي_ويبسوكيفي_ينيت": "websockify.websocketproxy.websockify_init",
    "ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت": "websockify.websocketserver.HttpWebSocket",
    "ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_سيند_ريسبونس": "websockify.websocketserver.HttpWebSocket.send_response",
    "ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_سيند_هيدير": "websockify.websocketserver.HttpWebSocket.send_header",
    "ويبسوكيفي_ويبسوكيتسيرفير_هتب_ويب_سوكيت_نهاية_هيديرس": "websockify.websocketserver.HttpWebSocket.end_headers",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير": "websockify.websocketserver.WebSocketRequestHandler",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين": "websockify.websocketserver.WebSocketRequestHandlerMixIn",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_واحد_ريكويست": "websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_one_request",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_وبجراد": "websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_upgrade",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_ريكويست_هاندلير_ميكس_ين_هاندل_ويبسوكيت": "websockify.websocketserver.WebSocketRequestHandlerMixIn.handle_websocket",
    "ويبسوكيفي_ويبسوكيتسيرفير_ويب_سوكيت_سيرفير": "websockify.websocketserver.WebSocketServer",
    "ويبسوكيفي_ويبسوكيفيسيرفير_كومباتيبل_ويب_سوكيت": "websockify.websockifyserver.CompatibleWebSocket",
    "ويبسوكيفي_ويبسوكيفيسيرفير_كومباتيبل_ويب_سوكيت_سيليكت_سوبروتوكول": "websockify.websockifyserver.CompatibleWebSocket.select_subprotocol",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير": "websockify.websockifyserver.WebSockifyRequestHandler",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_اوث_كونيكتيون": "websockify.websockifyserver.WebSockifyRequestHandler.auth_connection",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_برينت_ترافيك": "websockify.websockifyserver.WebSockifyRequestHandler.print_traffic",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_جديد_ويبسوكيت_كلينت": "websockify.websockifyserver.WebSockifyRequestHandler.new_websocket_client",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_دو_GET": "websockify.websockifyserver.WebSockifyRequestHandler.do_GET",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_دو_HEAD": "websockify.websockifyserver.WebSockifyRequestHandler.do_HEAD",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_ريكف_فراميس": "websockify.websockifyserver.WebSockifyRequestHandler.recv_frames",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سجل_ريكويست": "websockify.websockifyserver.WebSockifyRequestHandler.log_request",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سجل_ميساج": "websockify.websockifyserver.WebSockifyRequestHandler.log_message",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_أغلق": "websockify.websockifyserver.WebSockifyRequestHandler.send_close",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_بونج": "websockify.websockifyserver.WebSockifyRequestHandler.send_pong",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_بينج": "websockify.websockifyserver.WebSockifyRequestHandler.send_ping",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_سيند_فراميس": "websockify.websockifyserver.WebSockifyRequestHandler.send_frames",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فاليدات_كونيكتيون": "websockify.websockifyserver.WebSockifyRequestHandler.validate_connection",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فمسج": "websockify.websockifyserver.WebSockifyRequestHandler.vmsg",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_فينيش": "websockify.websockifyserver.WebSockifyRequestHandler.finish",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_قائمة_ديريكتوري": "websockify.websockifyserver.WebSockifyRequestHandler.list_directory",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_مسج": "websockify.websockifyserver.WebSockifyRequestHandler.msg",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل": "websockify.websockifyserver.WebSockifyRequestHandler.handle",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل_وبجراد": "websockify.websockifyserver.WebSockifyRequestHandler.handle_upgrade",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_هاندل_ويبسوكيت": "websockify.websockifyserver.WebSockifyRequestHandler.handle_websocket",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_ريكويست_هاندلير_وارن": "websockify.websockifyserver.WebSockifyRequestHandler.warn",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير": "websockify.websockifyserver.WebSockifyServer",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_بدء_سيرفير": "websockify.websockifyserver.WebSockifyServer.start_server",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_بول": "websockify.websockifyserver.WebSockifyServer.poll",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_توب_جديد_كلينت": "websockify.websockifyserver.WebSockifyServer.top_new_client",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_تيرمينات": "websockify.websockifyserver.WebSockifyServer.terminate",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_جلب_سجل_فد": "websockify.websockifyserver.WebSockifyServer.get_log_fd",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_جلب_لوجير": "websockify.websockifyserver.WebSockifyServer.get_logger",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دايمونيز": "websockify.websockifyserver.WebSockifyServer.daemonize",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_سيجتيرم": "websockify.websockifyserver.WebSockifyServer.do_SIGTERM",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_سيجينت": "websockify.websockifyserver.WebSockifyServer.do_SIGINT",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_دو_هاندشاك": "websockify.websockifyserver.WebSockifyServer.do_handshake",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_ستارتيد": "websockify.websockifyserver.WebSockifyServer.started",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_سوكيت": "websockify.websockifyserver.WebSockifyServer.socket",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_فالباك_سيجتشلد": "websockify.websockifyserver.WebSockifyServer.fallback_SIGCHLD",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_فمسج": "websockify.websockifyserver.WebSockifyServer.vmsg",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_مسج": "websockify.websockifyserver.WebSockifyServer.msg",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_مولتيبروسيسينج_سيجتشلد": "websockify.websockifyserver.WebSockifyServer.multiprocessing_SIGCHLD",
    "ويبسوكيفي_ويبسوكيفيسيرفير_ويب_سوكيفي_سيرفير_وارن": "websockify.websockifyserver.WebSockifyServer.warn",
}

WEBSOCKIFY_CONSTS = {
    "ويبسوكيفي_ويبسوكيت_ويب_سوكيت_GUID": "websockify.websocket.WebSocket.GUID",
}

IMPORT_MODULES = ['websockify', 'websockify.auth_plugins', 'websockify.sysloghandler', 'websockify.token_plugins', 'websockify.websocket', 'websockify.websocketproxy', 'websockify.websocketserver', 'websockify.websockifyserver']
IMPORT_CHECK = r"(?<![\w.])(?:websockify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBSOCKIFY_HELP = [
    "# websockify - مكتبة websockify للغة APL",
]

_WEBSOCKIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _websockify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBSOCKIFY_CONSTS:
        return WEBSOCKIFY_CONSTS[word]
    if word in WEBSOCKIFY_FUNCS:
        return WEBSOCKIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBSOCKIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBSOCKIFY_TOKEN.sub(_websockify_replace, text)
